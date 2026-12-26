# NIRS data during sandplay and interview: HbO signal report

Signal summary of the 4 recordings, written by `code/qc/hbo_report.py`.

- `report.html`: table and channel traces for each recording.
- `summary.json`: the same numbers.

Each subject folder represents a pair. Durations include one interval per sample. The recordings hold HbO only. MNE-Python does not open them, so they are read with h5py.
The report describes the signals and gives no pass/fail rating.
