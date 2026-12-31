[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000824-blue)](https://doi.org/10.82901/nemar.nm000824)

# NIRS data during sandplay and interview

This BIDS-NIRS derivative contains 4 simultaneous client–therapist recordings from simulated sandplay sessions and the interviews that followed. Each SNIRF file contains processed changes in oxygenated haemoglobin (HbO) for both members of one pair.

## Source

Michiko Akimoto, Takuma Tanaka, Junko Ito, Yasutaka Kubota and Akitoshi Seiyama. *NIRS data during sandplay and interview*. [Dryad version 4](https://datadryad.org/dataset/doi:10.5061/dryad.2z34tmpmt), DOI https://doi.org/10.5061/dryad.2z34tmpmt. The [version 4 file inventory](https://datadryad.org/api/v2/versions/156127/files) supplies file sizes and SHA-256 digests. Dryad releases the data under CC0-1.0 (see `LICENSE`).

Please also cite Akimoto et al. (2021), [Inter-Brain Synchronization During Sandplay Therapy: Individual Analyses](https://doi.org/10.3389/fpsyg.2021.723211), *Frontiers in Psychology*.

## Scope and participants

The study enrolled six client–therapist pairs (12 people). The authors excluded one pair after technical problems and analysed five pairs. Dryad lists five CSVs but supplies only four distinct recordings.

- The conversion used `Data_1.csv`, `Data_2.csv`, `Data_3.csv` and `Data_4.csv`.
- `Data_5.csv` duplicates `Data_4.csv` byte for byte. Both are 3,210,627 bytes with SHA-256 `65adc5c7eb12b6859b8a3877349ec91e0d33068d628cf6950b2319c9887c1d17`. Counting both would repeat one pair. A fifth distinct recording cannot be recovered from this release.
- The 4 subject folders and 4 rows of `participants.tsv` each use the pair as the recording unit. Together they represent eight people. Each pair shares one instrument and time axis. Treating each row as one person would undercount participants.
- There is no `sourcedata/` directory. The original CSVs remain on Dryad. This copy contains no source headers, paper PDF or sandtray images.

## Signals and units

The Shimadzu FOIRE-3000 sampled every 0.13 seconds (7.69 Hz, recorded as 7.69231 Hz in the sidecars). The converted files retain that interval. Across 28,164 samples the four recordings span 3,661.32 seconds (1.017 hours, counting one interval per sample). These are simultaneous recording hours, counted once per pair.

Each source CSV contains 40 `oxyHb` columns. Each SNIRF has 40 HbO channels in `/nirs/data1` (data type 99999, label HbO), ordered by source and detector. The four channel tables list 160 `NIRSCWHBO` rows in total. Although the study measured both oxy- and deoxyhaemoglobin, the CSVs and SNIRFs contain only HbO. They contain no HbR, total haemoglobin or raw light intensities. Conversion preserved the sample values and times without rescaling, filtering or resampling.

The channel tables declare `mM.cm` for concentration change multiplied by optical path length. This is a conversion convention based on the [Shimadzu brochure](https://www.shimadzu.com/an/sites/shimadzu.com.an/files/pim/pim_document_file/brochures/22410/c297-e089.pdf), pages 4 and 13. The CSV headers do not specify a unit. The paper reports 3 cm between source and detector. That spacing alone does not determine optical path length. Check scale before pooling recordings, as one has a median channel standard deviation of about 0.42 compared with 0.02–0.03 in the other three.

## Probe layout

The paper describes two arrays of eight sources and eight detectors over bilateral prefrontal and superior temporal regions. Each array measures 20 channels. Source and detector indices 1–8 form one array and 9–16 the other. The paper also assigns original channels 1–21 and 22–40 to the two roles, which conflicts with its 20-channel description. The conversion preserves the probe pairs without assigning clinical roles. Individual optode coordinates are unavailable and appear as NaN in SNIRF and `n/a` in the optode tables.

## Events

`task-sandplay` covers the complete recording. Each event table includes six boundaries from the CSV Event column. `Rest-start` and `Rest-end` delimit rest, `Task-start` and `Task-end` delimit sandplay, and `Interview-start` and `Interview-end` delimit the interview. Onsets are seconds from the first sample. The 24 boundaries are available in the TSVs only.

The tables also retain all 20 occurrences of code `1` from the Mark column. These correspond to the SNIRF stimulus entries. The source gives no experimental meaning for this code. Marker times can differ from the named boundaries. Durations are `n/a` because each row marks a time point.

## Ethics and use

The paper states:

> Written informed consent was obtained from all participants after the experimental procedure was fully explained. The committee on Research Ethics and Interest Conflict of Toyo Eiwa University and the Ethics Committee of Kyoto University approved all aspects of the study protocol, and the methods were performed according to relevant guidelines and regulations.

The Dryad usage notes ask, “Please use these datasets only for quantitative analyses.” The authors withheld sandtray pictures because consent did not cover other interpretations of the images.

## Directory layout

- `dataset_description.json`, `participants.tsv`, `participants.json`, `task-sandplay_events.json`, `CHANGES` and `LICENSE` describe the release.
- Each of the 4 `sub-*/nirs/` directories contains one SNIRF recording, NIRS and coordinate-system JSON files, and channel, optode and event tables.
- `code/conversion/` contains the converter and `restore_events.py`. The latter checks the sample values, times and markers against the four distinct exports before writing the event tables. See `code/README`.
- `derivatives/neuralreport/` contains a signal summary and trace plots in `report.html`, generated by `code/qc/hbo_report.py`. The report checks sample integrity, channel layout and timing. The script reads the files with h5py because MNE-Python 1.13.2 rejects single-chromophore haemoglobin recordings.
