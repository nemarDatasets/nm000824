# Review packet: dryad_10_5061_dryad_2z34tmpmt

- cid: dryad:10.5061/dryad.2z34tmpmt | family: table | census format: generic:csv | device: Shimadzu | licence: CC0-1.0 | census hours 1.25 | census participants 5
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/dryad_10_5061_dryad_2z34tmpmt/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/62b2aab6bb/scripts/fnirs_bids (commit 62b2aab6bb)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/62b2aab6bb/scripts/fnirs_bids/configs/dryad_10_5061_dryad_2z34tmpmt.json

## Gate report
```json
{
 "id": "dryad_10_5061_dryad_2z34tmpmt",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 117,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 80,
   "warning:JSON_KEY_RECOMMENDED": 37
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 4,
  "ok": 4,
  "data_exact": 4,
  "n_times_ok": 4,
  "time_equal": 4,
  "mne_ok": 0
 },
 "events": {
  "expected": 20,
  "tsv": 20,
  "src_stim_rows": 20,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 30,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 1
 },
 "files": 30,
 "bytes": 9797579,
 "subjects": 4,
 "hours": 1.017,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format table; formats seen {'table': 4, 'duplicates_by_fingerprint': 0}; selected 4; ok 4; fail 0; subjects 4 (census measured 5); hours 1.017; subject rules {'auto:folder': 4}
- errors: 0
- first and last recordings (of 4):
  - {"bids": "sub-p001/nirs/sub-p001_task-sandplay_nirs.snirf", "n_times_src": 6206, "n_times_out": 6206, "n_ch_src": 40, "data_exact": true, "time_equal": true, "events_src": 7, "events_tsv": 7, "events_from": "reader_stim", "fs": 7.69231, "duration_s": 806.78, "pos_dim": 0, "mne_ok": false, "notes": ["source/detector pairs from the export header pair list (40 pairs)", "Shimadzu text export (Hb values as exported; unit not stated in the file); source/detector indices are the Shimadzu channel numbers; Mark column codes -> events", "probe wavelengths [780.0, 805.0, 830.0] nm (hemoglobin-only source file) from source metadata: metadata text"], "types": {"NIRSCWHBO": 40}}
  - {"bids": "sub-p002/nirs/sub-p002_task-sandplay_nirs.snirf", "n_times_src": 6994, "n_times_out": 6994, "n_ch_src": 40, "data_exact": true, "time_equal": true, "events_src": 4, "events_tsv": 4, "events_from": "reader_stim", "fs": 7.69231, "duration_s": 909.22, "pos_dim": 0, "mne_ok": false, "notes": ["source/detector pairs from the export header pair list (40 pairs)", "Shimadzu text export (Hb values as exported; unit not stated in the file); source/detector indices are the Shimadzu channel numbers; Mark column codes -> events", "probe wavelengths [780.0, 805.0, 830.0] nm (hemoglobin-only source file) from source metadata: metadata text"], "types": {"NIRSCWHBO": 40}}
  - {"bids": "sub-p003/nirs/sub-p003_task-sandplay_nirs.snirf", "n_times_src": 8645, "n_times_out": 8645, "n_ch_src": 40, "data_exact": true, "time_equal": true, "events_src": 5, "events_tsv": 5, "events_from": "reader_stim", "fs": 7.69231, "duration_s": 1123.85, "pos_dim": 0, "mne_ok": false, "notes": ["source/detector pairs from the export header pair list (40 pairs)", "Shimadzu text export (Hb values as exported; unit not stated in the file); source/detector indices are the Shimadzu channel numbers; Mark column codes -> events", "probe wavelengths [780.0, 805.0, 830.0] nm (hemoglobin-only source file) from source metadata: metadata text"], "types": {"NIRSCWHBO": 40}}
  - {"bids": "sub-p004/nirs/sub-p004_task-sandplay_nirs.snirf", "n_times_src": 6319, "n_times_out": 6319, "n_ch_src": 40, "data_exact": true, "time_equal": true, "events_src": 4, "events_tsv": 4, "events_from": "reader_stim", "fs": 7.69231, "duration_s": 821.47, "pos_dim": 0, "mne_ok": false, "notes": ["source/detector pairs from the export header pair list (40 pairs)", "Shimadzu text export (Hb values as exported; unit not stated in the file); source/detector indices are the Shimadzu channel numbers; Mark column codes -> events", "probe wavelengths [780.0, 805.0, 830.0] nm (hemoglobin-only source file) from source metadata: metadata text"], "types": {"NIRSCWHBO": 40}}
- aggregates over recordings: {'data_exact': 4, 'time_equal': 4, 'mne_ok': 0, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 4, 'events_from_reader_stim': 4}

## Tree (top level + first subject; tree total 30 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-p001
- sub-p002
- sub-p003
- sub-p004
- task-sandplay_events.json
- sub-p001/nirs/sub-p001_task-sandplay_events.tsv
- sub-p001/nirs/sub-p001_task-sandplay_channels.tsv
- sub-p001/nirs/sub-p001_coordsystem.json
- sub-p001/nirs/sub-p001_optodes.tsv
- sub-p001/nirs/sub-p001_task-sandplay_nirs.snirf
- sub-p001/nirs/sub-p001_task-sandplay_nirs.json

## dataset_description.json
```
{
  "Name": "NIRS data during sandplay and interview",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC0-1.0",
  "Authors": [
    "Akimoto, Michiko",
    "Tanaka, Takuma",
    "Ito, Junko",
    "Kubota, Yasutaka",
    "Seiyama, Akitoshi"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.5061/dryad.2z34tmpmt",
    "https://datadryad.org/dataset/doi:10.5061/dryad.2z34tmpmt",
    "https://doi.org/10.3389/fpsyg.2021.723211"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "62b2aab6bb",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.5061/dryad.2z34tmpmt",
      "URL": "https://datadryad.org/dataset/doi:10.5061/dryad.2z34tmpmt"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.3389/fpsyg.2021.723211)."
}

```
## participants.tsv
```
participant_id
sub-p001
sub-p002
sub-p003
sub-p004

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
# NIRS data during sandplay and interview

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

Interactions between the client (Cl) and therapist (Th) evolve therapeutic relationships in psychotherapy. An interpersonal link or therapeutic space is implicitly developed wherein certain important elements are expressed and shared. However, neural basis of psychotherapy, especially of non-verbal [...]

## Source

- Repository: dryad (dryad:10.5061/dryad.2z34tmpmt)
- Dataset DOI: https://doi.org/10.5061/dryad.2z34tmpmt
- URL: https://datadryad.org/dataset/doi:10.5061/dryad.2z34tmpmt
- Creators (repository metadata): Akimoto, Michiko; Tanaka, Takuma; Ito, Junko; Kubota, Yasutaka; Seiyama, Akitoshi
- Publication year: 2021
- Licence stated by the source: CC0-1.0 (https://creativecommons.org/publicdomain/zero/1.0/legalcode)
- Associated paper: doi:10.3389/fpsyg.2021.723211 (Inter-Brain Synchronization During Sandplay Therapy: Individual Analyses) [paper link (confirmed, repo;reverse;title)]

## Contents of this copy

- Recordings converted: 4 of 4 selected (table files in the release); subjects: 4; total duration: 1.017 h.
- fNIRS recording files found by the census, by format: {'table': 4}. Only the table files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'csv': 5}. They stay available from the source repository.
- Tasks (BIDS task labels): sandplay.
- Device (census): Shimadzu.
- Wavelengths (census, nm): 780; 805; 830.
- Signal type (census): Hb concentration (table names/headers).
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWHBO': 160}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 4 converted subjects. Only participant_id is given as a column; see the notes below for what the release states about the participants.
- Each BIDS subject is one client-therapist pair recorded simultaneously with one Shimadzu system (source file Data_<n>.csv).
- Channels 1-20 and 21-40 belong to two identical 20-channel probe sets (emitters/detectors 1-8 and 9-16, from the file's channel definition line); which set is the client and which the therapist is not stated in the release.

## Conversion

- Shimadzu LABNIRS/FOIRE text exports were written to SNIRF 1.1. Hemoglobin columns became processed channels (SNIRF dataType 99999 with dataTypeLabel HbO/HbR/HbT; BIDS types NIRSCWHBO/NIRSCWHBR, HbT as MISC); values are unchanged. Source/detector indices are the probe pairs listed in the export header; no positions are stored (optodes n/a). Event codes from the marker (or Task) column became stim groups.
- Shimadzu text exports; only files whose header ends in a Time(sec)/oxyHb table are signals.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 0 of 4 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: Shimadzu text export (Hb values as exported; unit not stated in the file); source/detector indices are the Shimadzu channel numbers; Mark column codes -> events; probe wavelengths [780.0, 805.0, 830.0] nm (hemoglobin-only source file) from source metadata: metadata text; source/detector pairs from the export header pair list (40 pairs).

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (e) none.

## Events

- 20 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- Events are the Shimadzu Mark codes (code 1). The file's labelled Event column (Rest, Task, Interview start/end) is not converted in this version.

## Known gaps

- The release's Data_5.csv is a byte-identical copy of Data_4.csv; it was not converted, so the fifth pair described in the paper is not in the release..
- Only oxyHb was exported by the authors (no deoxyHb/totalHb)..
- Client and therapist channels are stored in one recording per pair (not split into separate BIDS subjects)..


```
## sample sub-p001/nirs/sub-p001_task-sandplay_nirs.json
```
{
  "TaskName": "sandplay",
  "SamplingFrequency": 7.69231,
  "NIRSChannelCount": 40,
  "NIRSSourceOptodeCount": 16,
  "NIRSDetectorOptodeCount": 16,
  "RecordingDuration": 806.78,
  "RecordingType": "continuous",
  "Manufacturer": "Shimadzu"
}

```
## sample sub-p001/nirs/sub-p001_task-sandplay_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S4_D2 hbo	NIRSCWHBO	S4	D2	n/a	n/a	good
S2_D2 hbo	NIRSCWHBO	S2	D2	n/a	n/a	good
S4_D4 hbo	NIRSCWHBO	S4	D4	n/a	n/a	good
S2_D4 hbo	NIRSCWHBO	S2	D4	n/a	n/a	good
S2_D1 hbo	NIRSCWHBO	S2	D1	n/a	n/a	good
S3_D4 hbo	NIRSCWHBO	S3	D4	n/a	n/a	good
S3_D1 hbo	NIRSCWHBO	S3	D1	n/a	n/a	good
S1_D1 hbo	NIRSCWHBO	S1	D1	n/a	n/a	good
S3_D3 hbo	NIRSCWHBO	S3	D3	n/a	n/a	good
S1_D3 hbo	NIRSCWHBO	S1	D3	n/a	n/a	good
S5_D7 hbo	NIRSCWHBO	S5	D7	n/a	n/a	good
S5_D5 hbo	NIRSCWHBO	S5	D5	n/a	n/a	good
S7_D7 hbo	NIRSCWHBO	S7	D7	n/a	n/a	good
S7_D5 hbo	NIRSCWHBO	S7	D5	n/a	n/a	good
S6_D5 hbo	NIRSCWHBO	S6	D5	n/a	n/a	good
S7_D8 hbo	NIRSCWHBO	S7	D8	n/a	n/a	good
S6_D8 hbo	NIRSCWHBO	S6	D8	n/a	n/a	good
S6_D6 hbo	NIRSCWHBO	S6	D6	n/a	n/a	good
S8_D8 hbo	NIRSCWHBO	S8	D8	n/a	n/a	good
S8_D6 hbo	NIRSCWHBO	S8	D6	n/a	n/a	good
S12_D10 hbo	NIRSCWHBO	S12	D10	n/a	n/a	good
S10_D10 hbo	NIRSCWHBO	S10	D10	n/a	n/a	good
S12_D12 hbo	NIRSCWHBO	S12	D12	n/a	n/a	good
S10_D12 hbo	NIRSCWHBO	S10	D12	n/a	n/a	good
S10_D9 hbo	NIRSCWHBO	S10	D9	n/a	n/a	good
S11_D12 hbo	NIRSCWHBO	S11	D12	n/a	n/a	good
S11_D9 hbo	NIRSCWHBO	S11	D9	n/a	n/a	good
S9_D9 hbo	NIRSCWHBO	S9	D9	n/a	n/a	good
S11_D11 hbo	NIRSCWHBO	S11	D11	n/a	n/a	good
S9_D11 hbo	NIRSCWHBO	S9	D11	n/a	n/a	good
S13_D15 hbo	NIRSCWHBO	S13	D15	n/a	n/a	good
S13_D13 hbo	NIRSCWHBO	S13	D13	n/a	n/a	good
S15_D15 hbo	NIRSCWHBO	S15	D15	n/a	n/a	good
S15_D13 hbo	NIRSCWHBO	S15	D13	n/a	n/a	good
S14_D13 hbo	NIRSCWHBO	S14	D13	n/a	n/a	good
S15_D16 hbo	NIRSCWHBO	S15	D
```
## sample sub-p001/nirs/sub-p001_task-sandplay_events.tsv
```
onset	duration	trial_type	value
8.45	n/a	1	1.0
43.29	n/a	1	1.0
47.06	n/a	1	1.0
47.71	n/a	1	1.0
48.49	n/a	1	1.0
417.69	n/a	1	1.0
804.83	n/a	1	1.0

```
## sample sub-p001/nirs/sub-p001_optodes.tsv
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
D1	detector	n/a	n/a	n/a	n/a	n/a	n/a
D2	detector	n/a	n/a	n/a	n/a	n/a	n/a
D3	detector	n/a	n/a	n/a	n/a	n/a	n/a
D4	detector	n/a	n/a	n/a	n/a	n/a	n/a
D5	detector	n/a	n/a	n/a	n/a	n/a	n/a
D6	detector	n/a	n/a	n/a	n/a	n/a	n/a
D7	detector	n/a	n/a	n/a	n/a	n/a	n/a
D8	detector	n/a	n/a	n/a	n/a	n/a	n/a
D9	detector	n/a	n/a	n/a	n/a	n/a	n/a
D10	detector	n/a	n/a	n/a	n/a	n/a	n/a
D11	detector	n/a	n/a	n/a	n/a	n/a	n/a
D12	detector	n/a	n/a	n/a	n/a	n/a	n/a
D13	detector	n/a	n/a	n/a	n/a	n/a	n/a
D14	detector	n/a	n/a	n/a	n/a	n/a	n/a
D15	detector	n/a	n/a	n/a	n/a	n/a	n/a
D16	detector	n/a	n/a	n/a	n/a	n/a	n/a

```
## sample sub-p001/nirs/sub-p001_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
