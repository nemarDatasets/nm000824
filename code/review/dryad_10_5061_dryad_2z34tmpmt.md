VERDICT: FIX

# QA review: dryad_10_5061_dryad_2z34tmpmt (sandplay therapy client-therapist pairs, Shimadzu CSV, HbO only)

## Summary
Five Shimadzu CSV exports (40 HbO channels, 7.69 Hz) became 5 subjects with exact data and time round trips and 24 = 24 events. Four problems need fixing:
- `Data_4.csv` and `Data_5.csv` are byte-identical, so one recording is deposited as two subjects.
- Each file is a client-therapist pair: 2 x 20 channels on two identical probe sets. This is not stated anywhere.
- The labelled `Event` column (Rest/Task/Interview start and end) is ignored. Events come from bare Mark code `1` instead.
- The emitter/detector pair line is replaced by invented S<k>_D<k> optodes.

## Findings

### P0-1 Duplicate recording deposited as two subjects (sub-p004 = sub-p005)
- Evidence: in the download dir, `md5sum` of Data_4.csv and Data_5.csv is identical (50489af3...). The conversion report shows the same n_times (6319), duration and events for p004 and p005. The census rec has no fingerprint (`fp`) for table recordings, so convert.py:99-111 never dedups the table family (`duplicates_by_fingerprint: 0` is no evidence here). The paper says six pairs, one lost to technical problems, i.e. 5 expected. The release therefore holds only 4 distinct pairs.
- Fix (config): `exclude_regex: "Data_5\\.csv$"`, `subjects_expected: 4`, and a known_gaps line that the release's Data_5.csv is a byte copy of Data_4.csv, so the fifth pair is not in the release. NEEDS_CODE: hash the bytes, or compare the data arrays, of table-family recordings when the census `fp` is missing.

### P1-2 Two people per file, undocumented (whole tree)
- Evidence: the paper text in the README describes client (Cl) / therapist (Th) pairs, and the title is "Inter-Brain Synchronization During Sandplay Therapy". Line 33 of every file (identical in all 5) lists 40 (T,R) pairs: channels 1-20 use T/R 1-8 and channels 21-40 use T/R 9-16 with the same geometry, i.e. two 20-channel probe sets. participants.tsv presents 5 single "participants", and README "Participants" says "5 converted subjects".
- Fix (config): a participants_note saying that each BIDS subject is one Cl-Th pair recorded simultaneously, that channels 1-20 and 21-40 are two probe sets, and that which set is client or therapist is not stated in the release (check the paper before stating it). NEEDS_CODE (same as osf_h7a82): a channel-range split to per-person recordings.

### P1-3 Labelled events ignored; Mark codes used instead (readers_vendor.read_shimadzu_txt, Mark-only stim)
- Evidence: the CSV has an `Event` column before `Time(sec)`. In every file it holds 6 labels: Rest-start, Rest-end, Task-start, Task-end, Interview-start, Interview-end. The output events.tsv uses Mark code `1` only (trial_type `1`, duration n/a; 7/4/5/4/4 marks per file), and those do not match the 6 labelled events one-to-one. The Shimadzu `Task` column is 0 throughout here (Block Design Off), and the `Count` column is not a marker.
- Fix (NEEDS_CODE): when an `Event`/text column exists, emit stims from its labels and pair `<X>-start`/`<X>-end` into onset + duration with trial_type `rest`/`task`/`interview`. Keep the Mark codes as a separate stim group (or drop them, documented). Until then, set `events_note` explaining that the events are Mark codes and that the labelled Event column was not converted.

### P1-4 Source/detector pairs stated in the file but replaced by S<k>_D<k> (readers_vendor.py:52-56,74)
- Evidence: see P1-2. Line 33 gives the real (T,R) pairs (16 T / 16 R). The output has NIRSSourceOptodeCount 40 / NIRSDetectorOptodeCount 40, and the README says "The tables carry no probe layout".
- Fix (NEEDS_CODE): same reader fix as in the figshare_28560008 and osf_h7a82 reviews.

### P2-5 README calls the 5 converted CSVs "not converted"
- "Other files in the release, not converted ...: {'csv': 5}". The release has exactly 5 CSV files and all were converted. Same dataset_text bug as in the other table-family reviews (NEEDS_CODE).

### P2-6 Task label unknown
- The dataset is "NIRS data during sandplay and interview", and the Event labels name the Rest/Task/Interview phases. Fix (config): `"task": "sandplay"` (the phases go into events once P1-3 is done).

### P3-7 Signal content
- Only oxyHb columns are exported (40 HbO channels, no HbR/HbT). SNIRF probe/wavelengths [780, 805, 830] come from "metadata text" (census), not the file. This is acceptable as documented in the reader note. Suggest stating "HbO only, as released" in known_gaps.

## Privacy
- The header carries Measured Date (a real date) and an `ID` code. Neither is copied: SNIRF metaDataTags give MeasurementDate/Time `unknown` and SubjectID p001, and the ID token is in the forbidden list (tokens_checked 1). Source codes `Data_<n>` were relabelled p###. No findings.

## Checks performed
- Packet, config (snapshot f6c1e2a18b), subject_map (lengths), census rec (5 paths, sizes, no fp), download dir listing + md5 of the 5 CSVs.
- Data_1 header layout (values not reproduced), line 33 pair parse (40 pairs, split 1-8 / 9-16; identical in all files), per-file counts of the Event/Mark/Task/Count columns.
- convert.py:95-116 dedup logic. h5py read of sub-p001 SNIRF (metaDataTags, wavelengths, measurementList).
- Gate: validator 0 errors, 5/5 exact round trips (independent), events 24 = 24 (counts Mark codes; blind to the Event column), privacy 0.

## Not covered
- Paper full text (client vs therapist channel set, phase durations); MNE load (coordinator); Hb unit (not stated; n/a correct).

## NEEDS_CODE
- P0-1 duplicate detection for table recordings without a census fingerprint.
- P1-2 channel-range split of hyperscanning files.
- P1-3 Shimadzu `Event` text column -> labelled events with start/end durations.
- P1-4 Shimadzu (T,R) pair line -> source/detector indices.
- P2-5 README "Other files" counts.

## PROPOSED_CONFIG
```json
{
 "reader": "shimadzu_txt",
 "table_note": "Shimadzu text exports; only files whose header ends in a Time(sec)/oxyHb table are signals.",
 "allow_failures": false,
 "exclude_regex": "Data_5\\.csv$",
 "task": "sandplay",
 "subjects_expected": 4,
 "subjects_evidence": "Release has Data_1..Data_5.csv; Data_5.csv is a byte-identical copy of Data_4.csv (md5), so 4 distinct client-therapist pairs; paper: six pairs, one lost to technical problems.",
 "participants_note": [
  "Each BIDS subject is one client-therapist pair recorded simultaneously with one Shimadzu system (source file Data_<n>.csv).",
  "Channels 1-20 and 21-40 belong to two identical 20-channel probe sets (emitters/detectors 1-8 and 9-16, from the file's channel definition line); which set is the client and which the therapist is not stated in the release."
 ],
 "events_note": "Events are the Shimadzu Mark codes (code 1). The file's labelled Event column (Rest, Task, Interview start/end) is not converted in this version.",
 "known_gaps": [
  "The release's Data_5.csv is a byte-identical copy of Data_4.csv; it was not converted, so the fifth pair described in the paper is not in the release.",
  "Only oxyHb was exported by the authors (no deoxyHb/totalHb).",
  "Client and therapist channels are stored in one recording per pair (not split into separate BIDS subjects)."
 ]
}
```
