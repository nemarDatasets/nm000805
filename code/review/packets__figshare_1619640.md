# Review packet: figshare_1619640

- cid: figshare:1619640 | family: table | census format: generic:mat | device: unknown | licence: CC-BY-4.0 | census hours unknown | census participants 8
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/figshare_1619640/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/fc98802212/scripts/fnirs_bids (commit fc98802212)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/fc98802212/scripts/fnirs_bids/configs/figshare_1619640.json

## Gate report
```json
{
 "id": "figshare_1619640",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 226,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 152,
   "warning:JSON_KEY_RECOMMENDED": 73,
   "warning:TOO_FEW_AUTHORS": 1
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 8,
  "ok": 8,
  "data_exact": 8,
  "n_times_ok": 8,
  "time_equal": 8,
  "mne_ok": 8
 },
 "events": {
  "expected": 1640,
  "tsv": 1640,
  "src_stim_rows": 1640,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 54,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 54,
 "bytes": 70134405,
 "subjects": 8,
 "hours": 3.304,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format table; formats seen {'table': 8, 'duplicates_by_fingerprint': 0}; selected 8; ok 8; fail 0; subjects 8 (census measured 8); hours 3.304; subject rules {'regex': 8}
- errors: 0
- first and last recordings (of 8):
  - {"bids": "sub-01/nirs/sub-01_task-motorexecution_nirs.snirf", "n_times_src": 15360, "n_times_out": 15360, "n_ch_src": 68, "data_exact": true, "time_equal": true, "events_src": 205, "events_tsv": 205, "events_from": "reader_stim", "fs": 10.42, "duration_s": 1474.09, "pos_dim": 0, "mne_ok": true, "notes": ["time from data[1][3]", "signal arrays without a probe layout: source/detector indices are the channel numbers", "channel labels in the source (data[1][2], channel order): Fc3A, Fc1A, Fc3L, Fc3M, Fc1M, C3A, C1A, C3L, C3M, C1M, Cp3A, Cp1A, Cp3L, Cp3M, Cp1M, Cp3P, Cp1P, Fc2A, Fc4A, Fc2M, Fc4M, Fc4L, C2A, C4A, C2M, C4M, C4L, Cp2A, Cp4A, Cp2M, Cp4M, Cp4L, Cp2P, Cp4P", "stimulus names mapped to one spelling per trigger code (dataset config trial_type_map)"], "types": {"NIRSCWAMPLITUDE": 68}}
  - {"bids": "sub-02/nirs/sub-02_task-motorexecution_nirs.snirf", "n_times_src": 15026, "n_times_out": 15026, "n_ch_src": 68, "data_exact": true, "time_equal": true, "events_src": 205, "events_tsv": 205, "events_from": "reader_stim", "fs": 10.42, "duration_s": 1442.03, "pos_dim": 0, "mne_ok": true, "notes": ["time from data[1][3]", "signal arrays without a probe layout: source/detector indices are the channel numbers", "channel labels in the source (data[1][2], channel order): Fc3A, Fc1A, Fc3L, Fc3M, Fc1M, C3A, C1A, C3L, C3M, C1M, Cp3A, Cp1A, Cp3L, Cp3M, Cp1M, Cp3P, Cp1P, Fc2A, Fc4A, Fc2M, Fc4M, Fc4L, C2A, C4A, C2M, C4M, C4L, Cp2A, Cp4A, Cp2M, Cp4M, Cp4L, Cp2P, Cp4P", "stimulus names mapped to one spelling per trigger code (dataset config trial_type_map)"], "types": {"NIRSCWAMPLITUDE": 68}}
  - {"bids": "sub-03/nirs/sub-03_task-motorexecution_nirs.snirf", "n_times_src": 15537, "n_times_out": 15537, "n_ch_src": 68, "data_exact": true, "time_equal": true, "events_src": 205, "events_tsv": 205, "events_from": "reader_stim", "fs": 10.42, "duration_s": 1491.07, "pos_dim": 0, "mne_ok": true, "notes": ["time from data[1][3]", "signal arrays without a probe layout: source/detector indices are the channel numbers", "channel labels in the source (data[1][2], channel order): Fc3A, Fc1A, Fc3L, Fc3M, Fc1M, C3A, C1A, C3L, C3M, C1M, Cp3A, Cp1A, Cp3L, Cp3M, Cp1M, Cp3P, Cp1P, Fc2A, Fc4A, Fc2M, Fc4M, Fc4L, C2A, C4A, C2M, C4M, C4L, Cp2A, Cp4A, Cp2M, Cp4M, Cp4L, Cp2P, Cp4P", "stimulus names mapped to one spelling per trigger code (dataset config trial_type_map)"], "types": {"NIRSCWAMPLITUDE": 68}}
  - {"bids": "sub-07/nirs/sub-07_task-motorexecution_nirs.snirf", "n_times_src": 16641, "n_times_out": 16641, "n_ch_src": 68, "data_exact": true, "time_equal": true, "events_src": 205, "events_tsv": 205, "events_from": "reader_stim", "fs": 10.42, "duration_s": 1597.02, "pos_dim": 0, "mne_ok": true, "notes": ["time from data[1][3]", "signal arrays without a probe layout: source/detector indices are the channel numbers", "channel labels in the source (data[1][2], channel order): Fc3A, Fc1A, Fc3L, Fc3M, Fc1M, C3A, C1A, C3L, C3M, C1M, Cp3A, Cp1A, Cp3L, Cp3M, Cp1M, Cp3P, Cp1P, Fc2A, Fc4A, Fc2M, Fc4M, Fc4L, C2A, C4A, C2M, C4M, C4L, Cp2A, Cp4A, Cp2M, Cp4M, Cp4L, Cp2P, Cp4P", "stimulus names mapped to one spelling per trigger code (dataset config trial_type_map)"], "types": {"NIRSCWAMPLITUDE": 68}}
  - {"bids": "sub-08/nirs/sub-08_task-motorexecution_nirs.snirf", "n_times_src": 15287, "n_times_out": 15287, "n_ch_src": 68, "data_exact": true, "time_equal": true, "events_src": 205, "events_tsv": 205, "events_from": "reader_stim", "fs": 10.42, "duration_s": 1467.08, "pos_dim": 0, "mne_ok": true, "notes": ["time from data[1][3]", "signal arrays without a probe layout: source/detector indices are the channel numbers", "channel labels in the source (data[1][2], channel order): Fc3A, Fc1A, Fc3L, Fc3M, Fc1M, C3A, C1A, C3L, C3M, C1M, Cp3A, Cp1A, Cp3L, Cp3M, Cp1M, Cp3P, Cp1P, Fc2A, Fc4A, Fc2M, Fc4M, Fc4L, C2A, C4A, C2M, C4M, C4L, Cp2A, Cp4A, Cp2M, Cp4M, Cp4L, Cp2P, Cp4P", "stimulus names mapped to one spelling per trigger code (dataset config trial_type_map)"], "types": {"NIRSCWAMPLITUDE": 68}}
- aggregates over recordings: {'data_exact': 8, 'time_equal': 8, 'mne_ok': 8, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 8, 'events_from_reader_stim': 8}

## Tree (top level + first subject; tree total 54 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- sub-06
- sub-07
- sub-08
- task-motorexecution_events.json
- sub-01/nirs/sub-01_task-motorexecution_channels.tsv
- sub-01/nirs/sub-01_task-motorexecution_nirs.snirf
- sub-01/nirs/sub-01_task-motorexecution_nirs.json
- sub-01/nirs/sub-01_coordsystem.json
- sub-01/nirs/sub-01_task-motorexecution_events.tsv
- sub-01/nirs/sub-01_optodes.tsv

## dataset_description.json
```
{
  "Name": "EEG-fNIRShybrid SMR BCI data S1-S8",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Buccino, Alessio"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.6084/m9.figshare.1619640",
    "https://figshare.com/articles/dataset/EEG_fNIRShybrid_SMR_BCI_data_S1_S8/1619640",
    "https://doi.org/10.1371/journal.pone.0146610"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "fc98802212",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.6084/m9.figshare.1619640",
      "URL": "https://figshare.com/articles/dataset/EEG_fNIRShybrid_SMR_BCI_data_S1_S8/1619640"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.1371/journal.pone.0146610)."
}

```
## participants.tsv
```
participant_id
sub-01
sub-02
sub-03
sub-04
sub-05
sub-06
sub-07
sub-08

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  }
}

```
## README
```
# EEG-fNIRShybrid SMR BCI data S1-S8

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

The dataset contains raw EEG and fNIRS recordings for motoThe dataset contains raw EEG and fNIRS recordings for motor execution of Right-Arm, Left-Arm, Right-Hand, and Left-Hand tasks. All information on the data can be foud in

## Source

- Repository: figshare (figshare:1619640)
- Dataset DOI: https://doi.org/10.6084/m9.figshare.1619640
- URL: https://figshare.com/articles/dataset/EEG_fNIRShybrid_SMR_BCI_data_S1_S8/1619640
- Creators (repository metadata): Buccino, Alessio
- Publication year: 2015
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.1371/journal.pone.0146610 (Hybrid EEG-fNIRS Asynchronous Brain-Computer Interface for Multiple Motor Tasks) [paper link (confirmed, reverse;title)]

## Contents of this copy

- Recordings converted: 8 of 8 selected (table files in the release); subjects: 8; total duration: 3.304 h.
- fNIRS recording files found by the census, by format: {'table': 8}. Only the table files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'mat': 8}. They stay available from the source repository.
- Tasks (BIDS task labels): motorexecution.
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 544}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 8 converted subjects. No per-subject demographic table was found in the release, so only participant_id is given.
- Paper text on participants (scope as stated in the paper, which may cover a subgroup or a larger sample than this release): "15 healthy right-handed male subjects, aged between 23 and 54 (average and standard deviation: 27.4±7.7), participated in the experiments, which lasted around 1"
- Paper text on age range (scope as stated in the paper, which may cover a subgroup or a larger sample than this release): "15 healthy right-handed male subjects, aged between 23 and 54 (average and standard deviation: 27.4±7.7), participated in the experiments, which lasted around 1"

## Conversion

- signal tables were written to SNIRF 1.1. Raw light-intensity columns became CW amplitude channels (SNIRF dataType 1, one channel per source-detector pair and wavelength); values are unchanged. The tables carry no probe pair list, so source/detector indices are the channel numbers of the export (S<k>_D<k>), not optode identities; no positions are stored (optodes n/a). Event codes from the marker (or Task) column became stim groups.
- MATLAB cell per subject (S<k>.mat): DataOrganization.txt "data{2,1} = nirs; ... nirs{1,1} = Fsnirs; nirs{2,1} = nnirschan; nirs{3,1} = nirslabels; nirs{4,1} = ttnirs; %% Raw signals (Time points x Nchannels) wavelength 1 NIRS nirs{5,1} = wl1; %% Raw signals (Time points x Nchannels) wavelength 2 NIRS nirs{6,1} = wl2;"; events data{3,1} = evt: "1st column: time of the events (starting from 0 and synchronzed with EEG and NIRS signals) 2nd column: code of the events: 10 -> starting block event (5 blocks of 20 trials each) 1 -> REST cue 3 -> RIGHT ARM 4 -> LEFT ARM 7 -> RIGHT HAND 8 -> LEFT HAND". Paper (PLoS One 2016, PMC4701662): "NIRScout 8-16, NIRx ... 12 sources and 12 detectors combined in 34 channels", "the sampling frequency was fnirs = 10.42 Hz, and the wavelength used were 760 nm and 850 nm".
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 8 of 8 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: channel labels in the source (data[1][2], channel order): Fc3A, Fc1A, Fc3L, Fc3M, Fc1M, C3A, C1A, C3L, C3M, C1M, Cp3A, Cp1A, Cp3L, Cp3M, Cp1M, Cp3P, Cp1P, Fc2A, Fc4A, Fc2M, Fc4M, Fc4L, C2A, C4A, C2M, C4M, C4L, Cp2A, Cp4A, Cp2M, Cp4M, Cp4L, Cp2P, Cp4P; signal arrays without a probe layout: source/detector indices are the channel numbers; stimulus names mapped to one spelling per trigger code (dataset config trial_type_map); time from data[1][3].

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (e) none.

## Events

- 1640 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.

## Known gaps

- wl1 = 760 nm and wl2 = 850 nm: the release names the arrays 'wavelength 1' / 'wavelength 2' and the paper lists 760 then 850 nm; NIRx NIRScout stores wavelength 1 = 760 nm in its .wl1 files; the mapping itself is not written in the release (reviewer to confirm).
- 34 channel labels (Fc3A, Fc1A, Fc3L ...) but no source/detector pairs in the release: source/detector indices are the channel numbers 1-34, labels kept in the conversion notes.
- EEG (data{1}) not converted; signal unit not stated -> n/a.


```
## sample sub-01/nirs/sub-01_task-motorexecution_nirs.json
```
{
  "TaskName": "motorexecution",
  "SamplingFrequency": 10.42,
  "NIRSChannelCount": 68,
  "NIRSSourceOptodeCount": 34,
  "NIRSDetectorOptodeCount": 34,
  "RecordingDuration": 1474.09,
  "RecordingType": "continuous",
  "Manufacturer": "NIRx",
  "ManufacturersModelName": "NIRScout"
}

```
## sample sub-01/nirs/sub-01_task-motorexecution_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 760	NIRSCWAMPLITUDE	S1	D1	760.0	n/a	good
S1_D1 850	NIRSCWAMPLITUDE	S1	D1	850.0	n/a	good
S2_D2 760	NIRSCWAMPLITUDE	S2	D2	760.0	n/a	good
S2_D2 850	NIRSCWAMPLITUDE	S2	D2	850.0	n/a	good
S3_D3 760	NIRSCWAMPLITUDE	S3	D3	760.0	n/a	good
S3_D3 850	NIRSCWAMPLITUDE	S3	D3	850.0	n/a	good
S4_D4 760	NIRSCWAMPLITUDE	S4	D4	760.0	n/a	good
S4_D4 850	NIRSCWAMPLITUDE	S4	D4	850.0	n/a	good
S5_D5 760	NIRSCWAMPLITUDE	S5	D5	760.0	n/a	good
S5_D5 850	NIRSCWAMPLITUDE	S5	D5	850.0	n/a	good
S6_D6 760	NIRSCWAMPLITUDE	S6	D6	760.0	n/a	good
S6_D6 850	NIRSCWAMPLITUDE	S6	D6	850.0	n/a	good
S7_D7 760	NIRSCWAMPLITUDE	S7	D7	760.0	n/a	good
S7_D7 850	NIRSCWAMPLITUDE	S7	D7	850.0	n/a	good
S8_D8 760	NIRSCWAMPLITUDE	S8	D8	760.0	n/a	good
S8_D8 850	NIRSCWAMPLITUDE	S8	D8	850.0	n/a	good
S9_D9 760	NIRSCWAMPLITUDE	S9	D9	760.0	n/a	good
S9_D9 850	NIRSCWAMPLITUDE	S9	D9	850.0	n/a	good
S10_D10 760	NIRSCWAMPLITUDE	S10	D10	760.0	n/a	good
S10_D10 850	NIRSCWAMPLITUDE	S10	D10	850.0	n/a	good
S11_D11 760	NIRSCWAMPLITUDE	S11	D11	760.0	n/a	good
S11_D11 850	NIRSCWAMPLITUDE	S11	D11	850.0	n/a	good
S12_D12 760	NIRSCWAMPLITUDE	S12	D12	760.0	n/a	good
S12_D12 850	NIRSCWAMPLITUDE	S12	D12	850.0	n/a	good
S13_D13 760	NIRSCWAMPLITUDE	S13	D13	760.0	n/a	good
S13_D13 850	NIRSCWAMPLITUDE	S13	D13	850.0	n/a	good
S14_D14 760	NIRSCWAMPLITUDE	S14	D14	760.0	n/a	good
S14_D14 850	NIRSCWAMPLITUDE	S14	D14	850.0	n/a	good
S15_D15 760	NIRSCWAMPLITUDE	S15	D15	760.0	n/a	good
S15_D15 850	NIRSCWAMPLITUDE	S15	D15
```
## sample sub-01/nirs/sub-01_task-motorexecution_events.tsv
```
onset	duration	trial_type	value
0.0	n/a	block_start	1.0
1.439539347	n/a	rest	1.0
9.500959693	n/a	right_hand	1.0
15.54702495	n/a	rest	1.0
23.51247601	n/a	right_arm	1.0
29.55854127	n/a	rest	1.0
37.61996161	n/a	left_hand	1.0
43.66602687	n/a	rest	1.0
51.72744722	n/a	right_hand	1.0
57.67754319	n/a	rest	1.0
65.73896353	n/a	right_arm	1.0
71.78502879	n/a	rest	1.0
79.84644914	n/a	left_hand	1.0
85.8925144	n/a	rest	1.0
93.95393474	n/a	left_hand	1.0
99.90403071	n/a	rest	1.0
107.9654511	n/a	left_arm	1.0
114.0115163	n/a	rest	1.0
122.0729367	n/a	left_arm	1.0
128.0230326	n/a	rest	1.0
136.084453	n/a	right_hand	1.0
142.1305182	n/a	rest	1.0
150.1919386	n/a	left_arm	1.0
156.2380038	n/a	rest	1.0
164.2034549	n/a	left_hand	1.0
170.2495202	n/a	rest	1.0
178.3109405	n/a	right_arm	1.0
184.3570058	n/a	rest	1.0
192.4184261	n/a	right_hand	1.0
198.3685221	n/a	rest	1.0
206.4299424	n/a	right_arm	1.0
212.4760077	n/a	rest	1.0
220.537428	n/a	right_arm	1.0
226.5834933	n/a	rest	1.0
234.6449136	n/a	right_hand	1.0
240.5950096	n/a	rest	1.0
248.6564299	n/a	left_arm	1.0
254.7024952	n/a	rest	1.0
262.7639155	n/a	left_arm	1.0
268.8099808	n/a	rest	1.0
276.7754319	n/a	left_hand	1.0
282.8214971	n/a	block_start	1.0
296.5451056	n/a	rest	1.0
304.6065259	n/a	right_arm	1.0
310.6525912	n/a	rest	1.0
318.7140115	n/a	left_hand	1.0
324.7600768	n/a	rest	1.0
332.8214971	n/a	left_arm	1.0
338.7715931	n/a	rest	1.0
346.8330134	n/a	left_arm	1.0
352.8790787	n/a	rest	1.0
360.940499	n/a	left_hand	1.0
366.9865643	n/a	rest	1.0
374.9520154	n/a	ri
```
## sample sub-01/nirs/sub-01_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	n/a	n/a	n/a	n/a	n/a	n/a
S2	source	n/a	n/a	n/a	n/a	n/a	n/a
S3	source	n/a	n/a	n/a	n/a	n/a	n/a
S4	source	n/a	n/a	n/a	n/a	n/a	n/a
S5	source	n/a	n/a	n/a	n/a	n/a	n/a
S6	source	n/a	n/a	n/a	n/a	n/a	n/a
S7	source	n/a	n/a	n/a	n/a	n/a	n/a
S8	source	n/a	n/a	n/a	n/a	n/a	n/a
S9	source	n/a	n/a	n/a	n/a	n/a	n/a
S10	source	n/a	n/a	n/a	n/a	n/a	n/a
S11	source	n/a	n/a	n/a	n/a	n/a	n/a
S12	source	n/a	n/a	n/a	n/a	n/a	n/a
S13	source	n/a	n/a	n/a	n/a	n/a	n/a
S14	source	n/a	n/a	n/a	n/a	n/a	n/a
S15	source	n/a	n/a	n/a	n/a	n/a	n/a
S16	source	n/a	n/a	n/a	n/a	n/a	n/a
S17	source	n/a	n/a	n/a	n/a	n/a	n/a
S18	source	n/a	n/a	n/a	n/a	n/a	n/a
S19	source	n/a	n/a	n/a	n/a	n/a	n/a
S20	source	n/a	n/a	n/a	n/a	n/a	n/a
S21	source	n/a	n/a	n/a	n/a	n/a	n/a
S22	source	n/a	n/a	n/a	n/a	n/a	n/a
S23	source	n/a	n/a	n/a	n/a	n/a	n/a
S24	source	n/a	n/a	n/a	n/a	n/a	n/a
S25	source	n/a	n/a	n/a	n/a	n/a	n/a
S26	source	n/a	n/a	n/a	n/a	n/a	n/a
S27	source	n/a	n/a	n/a	n/a	n/a	n/a
S28	source	n/a	n/a	n/a	n/a	n/a	n/a
S29	source	n/a	n/a	n/a	n/a	n/a	n/a
S30	source	n/a	n/a	n/a	n/a	n/a	n/a
S31	source	n/a	n/a	n/a	n/a	n/a	n/a
S32	source	n/a	n/a	n/a	n/a	n/a	n/a
S33	source	n/a	n/a	n/a	n/a	n/a	n/a
S34	source	n/a	n/a	n/a	n/a	n/a	n/a
D1	detector	n/a	n/a	n/a	n/a	n/a	n/a
D2	detector	n/a	n/a	n/a	n/a	n/a	n/a
D3	detector	n/a	n/a	n/a	n/a	n/a	n/a
D4	detector	n/a	n/a	n/a	n/a	n/a	n/a
D5	detector	n/a	n/a	n/a	n/a	n/a	n/a
D6	detector	n/a	n/a	n/a	n/a	n/a	n/a
D7	detector	n/a	n/a	n/a	n/a	n/a	n/a
D8	detector	n/a	n/
```
## sample sub-01/nirs/sub-01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
