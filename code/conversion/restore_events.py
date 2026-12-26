"""Restore Event boundaries from Dryad v4 after checking all HbO samples.

Run from the dataset root with the directory containing the five CSVs.
"""
import csv
import re
import sys
from pathlib import Path

import h5py
import numpy as np


def read_export(path):
    with path.open(encoding="latin-1", newline="") as stream:
        rows = list(csv.reader(stream))
    header = next(i for i, row in enumerate(rows) if "Time(sec)" in row)
    pairs = re.findall(r"\((\d+),(\d+)\)", rows[header - 2][1])
    if len(set(pairs)) != 40 or [s.strip() for s in rows[header][5:]] != ["oxyHb"] * 40:
        raise ValueError("Unexpected HbO layout")
    rows = rows[header + 1:]
    return pairs, rows


def restore(source):
    files = [source / f"Data_{i}.csv" for i in range(1, 6)]
    if files[-1].read_bytes() != files[-2].read_bytes():
        raise ValueError("Dryad v4 duplicate check failed")
    exports = [read_export(p) for p in files[:4]]
    outputs = {}
    for path in Path(".").glob("sub-*/nirs/*_nirs.snirf"):
        with h5py.File(path) as f:
            data = f["nirs/data1"]
            x = data["dataTimeSeries"][:]
            t = data["time"][:].ravel()
            channels = [data[f"measurementList{i}"] for i in range(1, 41)]
            if any(c["dataTypeLabel"][()] != b"HbO" for c in channels):
                raise ValueError("Unexpected chromophore")
            order = [(str(c["sourceIndex"][()]), str(c["detectorIndex"][()])) for c in channels]
            marks = f["nirs/stim1/data"][:, 0]
        candidates = [item for item in exports if len(item[1]) == len(t)]
        if len(candidates) != 1:
            raise ValueError("Cannot uniquely match recording")
        pairs, rows = candidates[0]
        values = np.array([r[5:] for r in rows], dtype=float)
        np.testing.assert_array_equal(x, values[:, [pairs.index(pair) for pair in order]])
        np.testing.assert_array_equal(t, [float(r[1]) for r in rows])
        np.testing.assert_array_equal(marks, [float(r[1]) for r in rows if r[3] == "1"])
        events = []
        for row in rows:
            if row[0]:
                if not re.fullmatch(r"(Rest|Task|Interview)-(start|end)", row[0]):
                    raise ValueError("Unrecognized event")
                events.append([row[1], "n/a", row[0], "n/a"])
            if row[3] == "1":
                events.append([row[1], "n/a", "1", "1.0"])
        outputs[path.with_name(path.name.replace("_nirs.snirf", "_events.tsv"))] = events
    if len(outputs) != 4 or len({len(rows) for _, rows in exports}) != 4:
        raise ValueError("Expected four distinct recordings")
    for path, events in outputs.items():
        with path.open("w", newline="") as stream:
            writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
            writer.writerow(["onset", "duration", "trial_type", "value"])
            writer.writerows(events)


if __name__ == "__main__":
    restore(Path(sys.argv[1]))
