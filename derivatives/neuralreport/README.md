# NIRS data during sandplay and interview: HbO signal report

Signal summary of the 4 recordings, written by `code/qc/hbo_report.py`.

- `report.html`: table and channel traces for each recording.
- `summary.json`: the same numbers.

Each subject folder represents a pair. Durations include one interval per sample. The recordings hold HbO only. MNE-Python does not open them, so they are read with h5py.
File integrity: PASS. All four recordings must load with 40 distinct HbO probe pairs matching the channel tables, finite samples, no constant channels and uniform 0.13 s timing consistent with the sidecars. These checks assess file integrity and do not establish physiological signal quality.
