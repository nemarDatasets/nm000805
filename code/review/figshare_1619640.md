VERDICT: PASS

# QA review: figshare_1619640 (EEG-fNIRS hybrid SMR BCI, S1-S8 MATLAB cells -> SNIRF, arrays reader), snapshot fc98802212, tree of 2026-11-05T08:19Z

## Summary
8 subjects (S1-S8.mat), one run each, NIRScout 34 channels x 2 wavelengths at 10.42 Hz, motor execution (arm/hand
left/right). An independent scipy/h5py read of S1.mat matches the SNIRF exactly (wl1/wl2 interleaved per channel,
time vector equal, wavelengths 760/850, events in seconds with the documented code mapping). No P0/P1. Follow-ups:
the S1_D1..S34_D34 "pairs" and optode counts of 34/34 are placeholders that contradict the paper's 12 sources / 12
detectors, the original channel labels are only in README notes, and a few README wording bugs.

## Findings

### P2-1 Placeholder source/detector topology is presented as real (34 sources, 34 detectors)
- Evidence: nirs.json `NIRSSourceOptodeCount: 34`, `NIRSDetectorOptodeCount: 34`; channels.tsv names `S1_D1 760` ...
  `S34_D34 850`; optodes.tsv lists S1-S34 and D1-D34. The release has only channel labels (data{2}{3}: Fc3A, Fc1A,
  ... Cp4P) and the paper states "12 sources and 12 detectors combined in 34 channels". The README Conversion
  paragraph and Known gaps do say indices are channel numbers, but the sidecars state a hardware fact that is false.
- Fix (NEEDS_CODE): for the arrays/table path without pairs, (a) add the source label to channels.tsv (extra column,
  e.g. `source_label`, described in a channels.json), and (b) either omit NIRSSourceOptodeCount/NIRSDetectorOptodeCount
  or add a nirs.json note (sidecar_extra, e.g. "NIRSPlacementScheme": "source channel labels Fc3A ... (34 channels,
  12 sources/12 detectors per paper); S/D indices in this copy are channel numbers"). (b) can be done now via config.

### P2-2 Wavelength order 760/850 is a convention, not stated in the release (already in Known gaps)
- Evidence: config maps data{2}{5} -> raw:760, data{2}{6} -> raw:850. DataOrganization.txt says only "wavelength 1" /
  "wavelength 2"; the paper lists 760 then 850 nm; NIRx .wl1 = shorter wavelength. Weak data check: mean raw intensity
  S1 wl1 0.254 < wl2 0.340, the usual NIRScout pattern (850 nm detected more strongly). I consider the mapping well
  supported; Known gaps line 1 says "reviewer to confirm": replace with the evidence above (config text only).

### P3-1 README "Original description" duplicated and cut
- README line 7 reads "...recordings for motoThe dataset contains raw EEG and fNIRS recordings for motor execution
  ... can be foud in": the repository text is repeated after a truncation and ends mid-sentence. Fix (code, shortening
  of repository metadata) or config description override.

### P3-2 README says the 8 .mat files are "not converted"
- "Other files in the release, not converted ...: {'mat': 8}" while the 8 S<k>.mat files are exactly what was
  converted (generic:mat census type counted as "other"). Fix (code, dataset_text): exclude converted paths from the
  "other files" count; DataOrganization.txt is the only other file.

### P3-3 events.tsv `value` is 1.0 for every row; the source trigger code is not kept as a column
- trial_type carries the mapped name (10 block_start, 1 rest, 3 right_arm, 4 left_arm, 7 right_hand, 8 left_hand, from
  DataOrganization.txt), value is the SNIRF stim amplitude. Optional: add the numeric code column.

### P3-4 Event gate counts the reader's own output
- events expected = reader stim rows (205 per run); README "counting events independently in the source" overstates
  it. My independent read agrees (S1: 205 rows, first event time 0.0 code 10). Code wording fix as in other reviews.

## Checks performed
- Packet (08:20:40, newer than gate_report 08:19:22), config configs/figshare_1619640.json @fc98802212, l7/tables
  facts file (DataOrganization.txt and paper quotes), l7/codeE row, gate.log.
- Gate: validator 0 errors (TOO_FEW_AUTHORS warning only; figshare lists one creator), roundtrip 8/8 exact, events
  1640 = 1640 (205 x 8 = 5 blocks x (1 + 20 x 2)), privacy 0 findings / 54 files, 8 subjects = census 8.
- Independent read (python -c, scipy.io + h5py) of staged S1.mat vs sub-01 SNIRF: data{2}: fs 10.42, time 15360
  samples from 0, step 1/10.42; dataTimeSeries == column-interleave(wl1, wl2) exactly; measurementList
  (source 1, wl 1), (source 1, wl 2), ...; probe wavelengths [760, 850]; data{3} evt (205 x 2) times are seconds (match
  events.tsv onsets, e.g. 1.4395 rest, 9.5010 code 7 = right_hand); stim1 `rest` onsets equal. EEG data{1} present
  (fs 250) and not converted, stated in Known gaps.
- Privacy: metaDataTags MeasurementDate `unknown`, SubjectID = label; labels 01-08 from S1-S8; no names/dates in
  README/sidecars; channels unit n/a (not stated in source).
- Metadata: Name/Authors/License CC-BY-4.0 from figshare, paper DOI 10.1371/journal.pone.0146610 confirmed in census;
  README quotes the paper's 15-subject sample with the scope disclaimer (release has 8).

## Not covered
- S2-S8 not independently re-read (gate round trip covers data/time). Paper full text not re-read for the 12x12 probe
  layout (no positions in the release either way). MNE load check is the coordinator's.
