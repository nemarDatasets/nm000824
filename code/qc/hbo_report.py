"""Write derivatives/neuralreport/ for this dataset, whose recordings hold HbO only.

MNE-Python refuses files with a single chromophore, so the SNIRF files are read with h5py.
Usage: python code/qc/hbo_report.py <dataset directory>   (needs h5py, numpy, matplotlib)
"""
import base64
import csv
import html
import io
import json
import sys
from pathlib import Path

import h5py
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


CRITERIA = ("All four recordings must load with 40 distinct HbO probe pairs matching "
            "the channel tables, finite samples, no constant channels and uniform "
            "0.13 s timing consistent with the sidecars. These checks assess file "
            "integrity and do not establish physiological signal quality.")


def measure(path):
    with h5py.File(path, "r") as f:
        data = f["nirs/data1/dataTimeSeries"][()]
        time = f["nirs/data1/time"][()].ravel()
        lists = [f[f"nirs/data1/measurementList{i}"] for i in range(1, 41)]
        pairs = [(f"S{c['sourceIndex'][()]}", f"D{c['detectorIndex'][()]}") for c in lists]
        hbo_only = all(c["dataTypeLabel"][()] == b"HbO" for c in lists)
    with path.with_name(path.name.replace("_nirs.snirf", "_channels.tsv")).open() as stream:
        channels = list(csv.DictReader(stream, delimiter="\t"))
    meta = json.loads(path.with_suffix(".json").read_text())
    if time.size < 2 or data.shape != (time.size, 40):
        raise ValueError(f"Unexpected dimensions in {path.name}")
    layout_ok = (hbo_only and len(set(pairs)) == 40 and meta["NIRSChannelCount"] == 40
                 and all(c["type"] == "NIRSCWHBO" for c in channels)
                 and pairs == [(c["source"], c["detector"]) for c in channels])
    timing_ok = (np.isfinite(time).all() and time[0] == 0
                 and np.allclose(np.diff(time), 0.13, atol=1e-8, rtol=0)
                 and np.isclose(meta["SamplingFrequency"], 1 / 0.13)
                 and np.isclose(meta["RecordingDuration"], time.size * 0.13))
    sd = data.std(axis=0)
    row = {
        "recording": path.name,
        "layout_ok": bool(layout_ok),
        "timing_ok": bool(timing_ok),
        "n_channels": int(data.shape[1]),
        "n_samples": int(data.shape[0]),
        "sampling_frequency_hz": round(float(1 / np.median(np.diff(time))), 4),
        "duration_s": round(float(time.size * np.median(np.diff(time))), 2),
        "non_finite_samples": int((~np.isfinite(data)).sum()),
        "constant_channels": int((sd == 0).sum()),
        "median_channel_sd_mM_cm": round(float(np.median(sd)), 4),
        "max_channel_sd_mM_cm": round(float(sd.max()), 4),
    }
    return row, time, data


def main(root):
    out = root / "derivatives" / "neuralreport"
    title = json.loads((root / "dataset_description.json").read_text())["Name"] + ": HbO signal report"
    files = sorted(root.glob("sub-*/nirs/*_nirs.snirf"))
    if not files:
        raise ValueError("No recordings found")
    rows, figs = [], []
    for path in files:
        row, time, data = measure(path)
        rows.append(row)
        fig, ax = plt.subplots(figsize=(9, 2.6))
        ax.plot(time, data - data.mean(axis=0), lw=0.5, alpha=0.4, color="#1f77b4")
        ax.plot(time, np.median(data - data.mean(axis=0), axis=1), lw=1.2, color="#ff7f0e")
        ax.set(xlabel="Time (s)", ylabel="HbO (mM cm)")
        ax.spines[["top", "right"]].set_visible(False)
        fig.tight_layout()
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=100, metadata={"Software": None})
        plt.close(fig)
        figs.append(base64.b64encode(buf.getvalue()).decode())

    passed = len(rows) == 4 and all(
        r["layout_ok"] and r["timing_ok"] and r["non_finite_samples"] == 0
        and r["constant_channels"] == 0 for r in rows
    )
    verdict = "PASS" if passed else "FAIL"
    summary = {
        "qc_passed": passed,
        "qc_criteria": CRITERIA,
        "n_subjects": len({p.parts[-3] for p in files}),
        "subject_unit": "client–therapist pair",
        "n_recordings": len(rows),
        "recording_hours": round(sum(r["duration_s"] for r in rows) / 3600, 4),
        "signal": "HbO only, as released",
        "reader": "h5py (MNE-Python does not open single-chromophore files)",
        "recordings": rows,
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")

    cols = list(rows[0])
    table = "<tr>" + "".join(f"<th>{html.escape(c)}</th>" for c in cols) + "</tr>"
    for r in rows:
        table += "<tr>" + "".join(f"<td>{html.escape(str(r[c]))}</td>" for c in cols) + "</tr>"
    body = "".join(
        f"<h2>{html.escape(r['recording'])}</h2><img alt='HbO traces' src='data:image/png;base64,{b}'>"
        for r, b in zip(rows, figs)
    )
    (out / "report.html").write_text(
        "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>" + html.escape(title) + "</title>"
        "<style>body{font-family:Arial,sans-serif;margin:2em}td,th{border:1px solid #ccc;padding:4px 8px}"
        "table{border-collapse:collapse;font-size:13px}</style></head><body><h1>" + html.escape(title) + "</h1>"
        "<p>Each recording covers one pair. Duration is sample count times sample interval. The unit follows the device convention. Blue: each channel with its mean removed. "
        "Orange: median over channels. No filtering is applied.</p>"
        f"<p>File integrity: {verdict}. {CRITERIA}</p>"
        f"<table>{table}</table>{body}</body></html>\n"
    )
    (out / "README.md").write_text(
        f"# {title}\n\n"
        f"Signal summary of the {len(rows)} recordings, written by `code/qc/hbo_report.py`.\n\n"
        "- `report.html`: table and channel traces for each recording.\n"
        "- `summary.json`: the same numbers.\n\n"
        "Each subject folder represents a pair. Durations include one interval per sample. The recordings hold HbO only. MNE-Python does not open them, so they are read with h5py.\n"
        f"File integrity: {verdict}. {CRITERIA}\n"
    )
    (out / "dataset_description.json").write_text(json.dumps({
        "Name": title,
        "BIDSVersion": "1.10.0",
        "DatasetType": "derivative",
        "GeneratedBy": [{"Name": "hbo_report.py", "Description": "code/qc/hbo_report.py in this dataset"}],
    }, indent=2) + "\n")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
