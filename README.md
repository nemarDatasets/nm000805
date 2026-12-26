# EEG-fNIRS hybrid SMR BCI data S9-S15

Note on dataset title: The dataset Name and README H1 use the exact upstream Figshare record title for part 2 (`EEG-fNIRS hybrid SMR BCI data S9-S15`, DOI 10.6084/m9.figshare.1619641.v1) for automated provenance matching. This NEMAR dataset combines BOTH upstream records — S1-S8 (DOI 10.6084/m9.figshare.1619640.v1) and S9-S15 (DOI 10.6084/m9.figshare.1619641.v1) — for 15 subjects total.

This BIDS conversion combines raw EEG and fNIRS recorded simultaneously from 15 healthy men during motor execution. It includes both modalities from all 15 MATLAB files across the two Figshare releases (eight participants and seven participants). The conversion excludes both source ZIP archives, all 15 MATLAB originals and the paper PDF.

## Source

- Buccino, Alessio. *EEG-fNIRShybrid SMR BCI data S1-S8*. Figshare, version 1. [Record](https://figshare.com/articles/dataset/EEG_fNIRShybrid_SMR_BCI_data_S1_S8/1619640/1) · https://doi.org/10.6084/m9.figshare.1619640.v1
- Buccino, Alessio. *EEG-fNIRS hybrid SMR BCI data S9-S15*. Figshare, version 1. [Record](https://figshare.com/articles/dataset/EEG_fNIRS_hybrid_SMR_BCI_data_S9_S15/1619641/1) · https://doi.org/10.6084/m9.figshare.1619641.v1
- Buccino, Keles and Omurtag (2016). [Hybrid EEG-fNIRS Asynchronous Brain-Computer Interface for Multiple Motor Tasks](https://doi.org/10.1371/journal.pone.0146610). *PLOS ONE*.

Both Figshare records use the Creative Commons Attribution 4.0 International license (CC-BY-4.0). See LICENSE. Please cite both releases and the paper.

## Directory layout

The root contains the dataset description, license, change history, participant table and dictionary, and task event dictionary. Each of the 15 `sub-*` folders has an `eeg/` directory with a BrainVision triplet and a `nirs/` directory with a SNIRF recording. Both contain recording sidecars, channel tables and event tables. The fNIRS folders also contain optode tables and coordinate system descriptions.

## Recording inventory

| Data type | Participants | Recordings | Format | Signals per recording | Sampling rate |
| --- | ---: | ---: | --- | ---: | ---: |
| EEG | 15 | 15 | BrainVision | 21 EEG channels | 250 Hz |
| fNIRS | 15 | 15 | SNIRF | 68 amplitude signals | 10.42 Hz |

There are 15 participant directories and no separate session directories. The 30 recordings comprise 15 BrainVision EEG triplets (.vhdr, .vmrk, .eeg) and 15 SNIRF files (.snirf), one recording of each modality per participant. The channel tables contain 315 EEG rows and 1,020 NIRSCWAMPLITUDE rows in total. The 15 pairs cover about 6.248 hours of simultaneous acquisition. Summing sample counts divided by sampling frequency gives 6.2481 hours for EEG and 6.2482 hours for fNIRS. The two totals describe the same experiments. Conversion preserved the sampling rates without filtering, cropping or resampling.

- EEG uses BrainVision format at 250 Hz with 21 channels per recording. The paper describes a BioSignal Group microEEG, FCz reference, Fpz ground and Brain Products actiCAP 128. The recorded labels T3 and T4 are retained where the paper lists C5 and C6. The converter interpreted the source amplitudes as microvolts based on their distribution. The BrainVision headers specify µV.
- fNIRS uses SNIRF 1.1 at 10.42 Hz with 68 continuous-wave amplitude signals per recording. The NIRx NIRScout 8–16 acquired 34 optical channels at two wavelengths. The conversion assigns 760 and 850 nm to the first and second arrays following NIRScout conventions and the order in the paper. The source labels the arrays by number. The paper describes 12 sources and 12 detectors. The 34 source and detector indices in the files represent channel order because the MATLAB data lack physical pair assignments. Coordinates are unavailable (NaN in SNIRF and n/a in the optode tables).

## Task and events

The task label `motorexecution` covers five blocks of 20 trials each. Each modality has 3,075 event rows (205 per participant). Use `trial_type` to compare conditions across modalities. The EEG event tables use zero duration for instantaneous markers. The fNIRS tables use `n/a` for duration. The EEG values below are converted BrainVision event identifiers. The fNIRS value is a stimulus amplitude of 1 for every marker.

| Trial type | Meaning | EEG value |
| --- | --- | --- |
| block_start | Beginning of a block | 1 |
| left_arm | Raise the left arm | 2 |
| left_hand | Grip with the left hand | 3 |
| rest | Rest cue | 4 |
| right_arm | Raise the right arm | 5 |
| right_hand | Grip with the right hand | 6 |

## Ethics

Buccino et al. (2016), Methods, describe consent and approval.

> Subjects completed and signed a written informed consent document before each experiment and were compensated for their participation. The research was approved by the Institutional Review Board (IRB) at University of Houston.

## Conversion and quality control

The fNIRS conversion scripts and historical checks are in `code/`. The historical fNIRS quality table covers eight recordings. Reproduction requires external archives and input records as described in `code/README`. The EEG metadata and timeline checks cover all 15 EEG files. The light report uses a subset of up to three participants for its figures and is in `derivatives/neuralreport/report.html`. The fNIRS quality measures are in `code/qc/recordings.tsv`.
