"""Reproduce this corrected private fNIRS deposit from its sourcedata/ (fix1108 item12).

The converter snapshot and config are bundled under code/conversion/scripts; the original source-code -> BIDS-label
map is sourcedata/participant_labels.tsv. A configured pin reads that map (not a campaign path). Inputs holding source file
paths are under sourcedata/conversion_inputs/; the code/ inputs are retained for documentation. The archives are
prefetched in one pass, the converter runs, and metadata curated after conversion (paper matches etc., whose values are
not signal samples) is overlaid from code/conversion/metadata_overlay/. For nm000805 the authors' EEG is re-converted
by the already deposited modal1108 code; it is not read from the existing converted EEG. No input is modified.
"""
import argparse
import csv
import glob
import json
import os
import re
import shutil
import sys
import types

ap = argparse.ArgumentParser()
for k in ('--id', '--source', '--inputs', '--out', '--work', '--config', '--commit'):
    ap.add_argument(k, required=k != '--config')
a = ap.parse_args()
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
a.out=os.path.abspath(a.out);a.work=os.path.abspath(a.work)
for dest in (a.out,a.work):
    if os.path.commonpath([os.path.realpath(dest),os.path.realpath(ROOT)]) in (os.path.realpath(dest),os.path.realpath(ROOT)):
        raise ValueError('output/work must not overlap the input deposit')
sys.path.insert(0, os.path.join(HERE, 'scripts'))
from fnirs_bids import convert as C
plan = json.load(open(os.path.join(a.inputs, 'plan_row.json')))
row = json.load(open(os.path.join(a.inputs, 'census_row.json')))
old = plan['local_path'].rstrip('/')
src = os.path.abspath(a.source)


def reroot(x):
    if isinstance(x, str):
        return x.replace(old, src)
    if isinstance(x, list):
        return [reroot(v) for v in x]
    if isinstance(x, dict):
        return {k: reroot(v) for k, v in x.items()}
    return x


plan = reroot(plan)
plan['local_path'] = src
row = reroot(row)
meas = reroot(json.load(open(os.path.join(a.inputs, 'census_measure.json'))))
C.load_plan = lambda pid: plan
C.load_row = lambda cid: row
C.load_measure = lambda cid: meas
# Stage compressed archive members in one pass. The converter uses the same Stager/work dir and finds these cached
# copies. This changes no reading or selection; it avoids decompressing the 7z of osf_sm7yt once per recording.
os.makedirs(a.work, exist_ok=True)
from fnirs_bids.stage import Stager
st = Stager(src, a.work)
for arch in sorted({r['path'].split('!')[0] for r in meas.get('recordings', []) if '!' in r.get('path', '')}):
    if not os.path.exists(os.path.join(src, arch)):
        continue
    if re.search(r'(?i)\.(7z|zip|tgz|tar\.gz)$', arch):
        members = st.members([arch])
        wanted = [m for m in members if re.search(r'(?i)\.(nirs|snirf|hdr|wl[123]|evt|mat|json|tsv|txt)$', m)
                  and '__MACOSX' not in m and '/._' not in m]
        if wanted:
            st.resolve_many([arch + '!' + m for m in wanted])
argv = ['--id', a.id, '--out', a.out, '--work', a.work, '--commit', a.commit, '--limit', '0']
if a.config and os.path.exists(a.config):
    argv += ['--config', a.config]
rc = C.main(argv)
if rc:
    sys.exit(rc)
# The deposited EEG complement (nm000805): run the original modal1108 converter on the two source zips. Its context
# is supplied from the freshly reproduced NIRS, not from a campaign repository or the existing EEG.
if a.id == 'figshare_1619640' and os.path.isdir(os.path.join(ROOT, 'code', 'modalities', 'scripts', 'fnirs_modal')):
    sys.path.insert(0, os.path.join(ROOT, 'code', 'modalities', 'scripts'))
    from fnirs_modal import sync, anon
    from fnirs_modal.datasets import figshare_1619640 as M
    from fnirs_modal.writers import entities
    m = {}
    for r in csv.DictReader(open(os.path.join(ROOT, 'sourcedata', 'participant_labels.tsv')), delimiter='\t'):
        m[r['source_code']] = r['bids_label']
    runs = []
    for f in sorted(glob.glob(os.path.join(a.out, 'sub-*', '**', '*_nirs.snirf'), recursive=True)):
        e = dict(re.findall(r'(sub|ses|task|acq|run)-([A-Za-z0-9]+)', os.path.basename(f)))
        ev = f[:-len('_nirs.snirf')] + '_events.tsv'
        runs.append({'sub': e.get('sub'), 'ses': e.get('ses'), 'task': e.get('task'), 'acq': e.get('acq'), 'run': e.get('run'),
                     'snirf': os.path.relpath(f, a.out), 'events': os.path.relpath(ev, a.out) if os.path.exists(ev) else None})

    class Ctx:
        pass
    ctx = Ctx()
    ctx.work_id, ctx.nm = a.id, 'nm000805'
    ctx.W = a.work
    os.makedirs(os.path.join(ctx.W, 'conv'), exist_ok=True)
    with open(os.path.join(ctx.W, 'conv', 'forbidden_tokens.txt'), 'w') as f:
        f.write('')
    ctx.release, ctx.base, ctx.tree = src, a.out, a.out
    ctx.scratch = os.path.join(a.work, 'eeg_scratch')
    ctx.addon = os.path.join(a.work, 'eeg_report')
    ctx.rev = 'portable reproduction'
    ctx.submap, ctx.runs = m, runs
    ctx.report = {'work_id': a.id, 'nm': 'nm000805', 'items': [], 'skipped': []}
    ctx.policy, _ = anon.deposit_date_policy(a.out)
    os.makedirs(ctx.scratch, exist_ok=True)
    os.makedirs(ctx.addon, exist_ok=True)

    def run_of(sub, ses=None, run=None, task=None):
        rr = [r for r in runs if r['sub'] == sub and r['ses'] == ses and r['run'] == run and (task is None or r['task'] == task)]
        if len(rr) != 1:
            raise LookupError('No unique reproduced NIRS run for the EEG')
        return rr[0]
    ctx.run_of = run_of
    ctx.nirs_onsets = lambda r, trial_types=None: sync.read_onsets(os.path.join(a.out, r['events']), trial_types) if r.get('events') else []
    # The same two archives, under their sourcedata names instead of the campaign's numeric directory names.
    M.ZIPS = ('figshare_1619640/EEG-fNIRS hybrid SMR BCI data S1-S8.zip',
              'figshare_1619641/EEG-fNIRS hybrid SMR BCI data S9-S15.zip')
    M.convert(ctx)
    if len(ctx.report['items']) != 15:
        raise RuntimeError('EEG reproduction did not produce all 15 recordings')
# Independently verify source-derived events/channels/optodes/coordinate tables BEFORE the curation overlay.
# Missing tables or a changed field must fail; the overlay must never make a source-converter mismatch tautological.
import hashlib
expected=json.load(open(os.path.join(HERE,'source_derived_metadata.json')))
bad=[]
for r in expected['files']:
    p=os.path.join(a.out,r['path'])
    if not os.path.isfile(p):bad.append('missing source-derived table')
    elif hashlib.sha256(open(p,'rb').read()).hexdigest()!=r['sha256']:bad.append('different source-derived table')
if bad:
    from collections import Counter
    print('REPRO12_SOURCE_METADATA_FAIL',dict(Counter(bad)))
    raise ValueError('source-derived metadata differs before curation overlay')
print('REPRO12_SOURCE_METADATA_OK',len(expected['files']))
# Apply only the deposited post-conversion metadata, with an integrity check. No signal file is allowed here.
ov = os.path.join(HERE, 'metadata_overlay')
manifest = json.load(open(os.path.join(HERE, 'metadata_overlay.json')))
for r in manifest['files']:
    rel = r['path']
    if not rel.endswith(('.json', '.tsv')) and rel not in ('README', 'CHANGES'):
        raise ValueError('non-metadata path in the overlay')
    p = os.path.join(ov, rel)
    b = open(p, 'rb').read()
    if hashlib.sha256(b).hexdigest() != r['sha256']:
        raise ValueError('metadata-overlay checksum mismatch')
    dst = os.path.join(a.out, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(p, dst)
print('REPRODUCE12_DONE', a.id, 'converter', a.commit, 'post_conversion_metadata', len(manifest['files']))
