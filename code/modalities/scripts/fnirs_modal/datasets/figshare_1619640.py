"""nm000805 / figshare_1619640 (+ figshare_1619641, S9-S15; Buccino et al. 2016, hybrid EEG-fNIRS BCI): each S<k>.mat holds a
MATLAB cell 'data': data{1} = eeg {Fs; n channels; labels; time points; raw signals (time x channels)}, data{2} = nirs (converted
in this copy), data{3} = evt (time in s 'starting from 0 and synchronized with EEG and NIRS signals', code) per the release's
DataOrganization.txt. Subject <k> -> deposit label via sourcedata/participant_labels.tsv (code rule of the fNIRS config: S(\\d+).mat).
The EEG signals are written as BrainVision (32-bit float, microvolts). The release does not state the EEG unit: it is decided
from the data (median absolute value) and the numbers are recorded; ambiguous magnitudes stop the conversion.
Events: evt with the fNIRS conversion's code names (10 block_start, 1 rest, 3 right_arm, 4 left_arm, 7 right_hand, 8 left_hand),
onsets relative to the first EEG time point.
"""
from __future__ import annotations

import io
import os
import re
import zipfile

import numpy as np

from .common import eeg_item, line_noise, summarise, sync_details, sync_sentence, units_sentence, write_deposit_report

ZIPS = ('1619640/EEG-fNIRS hybrid SMR BCI data S1-S8.zip', '1619641/EEG-fNIRS hybrid SMR BCI data S9-S15.zip')
RX = re.compile(r'/S(\d+)\.mat$')
CODES = {10: 'block_start', 1: 'rest', 3: 'right_arm', 4: 'left_arm', 7: 'right_hand', 8: 'left_hand'}
TASK = 'motorexecution'


def _scalar(v):
    return float(np.ravel(v)[0])


def _labels(v):
    out = []
    for x in np.ravel(v):
        x = np.ravel(x)
        out.append(str(x[0]).strip() if x.size else '')
    return out


def _type(name):
    u = name.upper()
    if u.startswith('EOG'):
        return 'eog'
    if u.startswith('EMG'):
        return 'emg'
    if u.startswith(('ECG', 'EKG')):
        return 'ecg'
    return 'eeg'


def convert(ctx):
    import mne
    import scipy.io as sio
    mne.set_log_level('ERROR')
    unit_dec, n_src = [], 0
    figshare_dir = os.path.dirname(ctx.release.rstrip('/'))   # the release dir is <data>/figshare/1619640
    for zrel in ZIPS:
        zf = zipfile.ZipFile(os.path.join(figshare_dir, zrel))
        for n in sorted(i.filename for i in zf.infolist() if RX.search(i.filename)):
            n_src += 1
            code = RX.search(n).group(1)
            sub = ctx.submap.get(code)
            if sub is None or not any(r['sub'] == sub and r['task'] == TASK for r in ctx.runs):
                ctx.report['skipped'].append({'source': f'{os.path.basename(zrel)}!{n}', 'reason': 'subject not in the deposit'})
                continue
            m = sio.loadmat(io.BytesIO(zf.read(n)), squeeze_me=False)
            d = m['data']
            eeg, evt = d[0, 0], d[2, 0]
            fs = _scalar(eeg[0, 0])
            labels = _labels(eeg[2, 0])
            tt = np.ravel(eeg[3, 0]).astype(float)
            x = np.asarray(eeg[4, 0], dtype=float)
            if x.shape[0] != tt.size and x.shape[1] == tt.size:
                x = x.T
            if x.shape != (tt.size, len(labels)):
                raise ValueError(f'S{code}: EEG array {x.shape} does not match {tt.size} time points x {len(labels)} labels')
            dt = np.diff(tt)
            if abs(float(np.median(dt)) * fs - 1) > 1e-3 or float(np.max(np.abs(dt * fs - 1))) > 0.01:
                raise ValueError(f'S{code}: EEG time vector is not regular at Fs={fs}')
            med = float(np.median(np.abs(x[:int(min(len(tt), 60 * fs))])))
            if 1.0 <= med <= 1000.0:
                scale, unit = 1e-6, 'microvolts'
            elif 1e-7 <= med <= 1e-3:
                scale, unit = 1.0, 'volts'
            else:
                raise ValueError(f'S{code}: EEG magnitude median |x|={med:.3g} does not identify the unit')
            unit_dec.append({'sub': sub, 'median_abs_raw': round(med, 6), 'decided_unit': unit, 'fs': fs})
            info = mne.create_info(labels, fs, [_type(c) for c in labels])
            raw = mne.io.RawArray((x * scale).T, info, verbose=False)
            ev = np.asarray(evt, dtype=float)
            if ev.ndim == 2 and ev.shape[1] >= 2:
                on = ev[:, 0] - tt[0]
                desc = [CODES.get(int(c), f'code_{int(c)}') for c in ev[:, 1]]
                keep = (on >= 0) & (on <= raw.times[-1])
                raw.set_annotations(mne.Annotations(on[keep], [0.0] * int(keep.sum()), [desc[i] for i in np.flatnonzero(keep)]))
            lf = line_noise(raw)[0]
            eeg_item(ctx, raw, sub, TASK, source=f'{os.path.basename(zrel)}!S{code}.mat', fmt='BrainVision',
                     sidecar={'PowerLineFrequency': lf if lf else 'n/a', 'EEGReference': 'n/a'})
    ctx.report['source_files'] = n_src
    ctx.report['unit_decision'] = unit_dec
    s = summarise(ctx)
    ctx.report['summary'] = s
    write_deposit_report(ctx, 'EEG', {'unit_decision': unit_dec})
    units = sorted({u['decided_unit'] for u in unit_dec})
    meds = sorted(u['median_abs_raw'] for u in unit_dec)
    section = f"""## EEG (added to this copy)

- Each S<k>.mat of the release (figshare 1619640 S1-S8 and 1619641 S9-S15) holds the EEG next to the fNIRS (data{{1}}: sampling rate, channel labels, time points, raw signals, per DataOrganization.txt). The EEG of the {s['n']} subjects of this copy was added under sub-*/eeg/ (task motorexecution, as the fNIRS files), written as BrainVision (32-bit float, microvolts). Total duration {s['hours']} h; sampling rate {', '.join(str(x) for x in s['sfreqs'])} Hz.
- Channels (counts over all recordings): {s['types']}; names as in the release; channels labelled EOG/EMG/ECG typed so, all others EEG.
- Unit: the release does not state the EEG unit. The raw values have a median absolute value of {meds[0]}-{meds[-1]} per recording (first 60 s), which identifies them as {', '.join(units)}; they were scaled accordingly. {units_sentence(s, 'the decision above')}
- Events: the event matrix of the release (shared by EEG and fNIRS: 10 block_start, 1 rest, 3 right_arm, 4 left_arm, 7 right_hand, 8 left_hand; onsets relative to the first EEG time point). Sync check against the fNIRS events.tsv (one constant offset per recording, tolerance 0.1 s or 1.5 fNIRS samples, whichever is larger): {sync_sentence(s)}. {sync_details(ctx)} Per-recording numbers are in code/modalities/eeg_report.json.
- PowerLineFrequency: from the EEG spectrum of each recording (n/a where neither 50 nor 60 Hz stands out); EEGReference: not stated in the release (n/a).
"""
    replace = [('- EEG (data{1}) not converted; signal unit not stated -> n/a.',
                "- EEG (data{1}) is included (section 'EEG (added to this copy)'); its unit is not stated by the release and was "
                'decided from the data.')]
    changes = (f"- Added EEG: data{{1}} of every S<k>.mat ({s['n']} subjects) under sub-*/eeg/ as BrainVision, unit decided from the "
               "data (recorded in code/modalities/eeg_report.json), events from the shared event matrix; code/modalities/ "
               "(converter and report); README section 'EEG (added to this copy)'; dataset_description GeneratedBy entry for "
               "the conversion.")
    return {'modalities': ['EEG'], 'readme_section': section, 'readme_replace': replace, 'changes': changes,
            'proposed_name': None}   # the deposit name already says EEG-fNIRS
