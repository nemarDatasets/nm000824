"""Run fnirs_bids.convert with the bundled census inputs and sourcedata/ as the release root (metadata enrichment)."""
import argparse, json, os, sys
ap = argparse.ArgumentParser()
for k in ('--id', '--source', '--inputs', '--out', '--work', '--config', '--commit'):
    ap.add_argument(k, required=k not in ('--config',))
a = ap.parse_args()
sys.path.insert(0, os.getcwd())
from fnirs_bids import convert as C
plan = json.load(open(os.path.join(a.inputs, 'plan_row.json')))
row = json.load(open(os.path.join(a.inputs, 'census_row.json')))
old = plan['local_path'].rstrip('/')
src = os.path.abspath(a.source)
def reroot(x):
    if isinstance(x, str):
        return x.replace(old, src)
    if isinstance(x, list):
        return [reroot(v) for v in x]
    if isinstance(x, dict):
        return {k: reroot(v) for k, v in x.items()}
    return x
plan = reroot(plan); row = reroot(row)
# Reconstruct the inventory directly from the five Dryad v4 exports.
from pathlib import Path
import csv
exports = [Path(src) / f"Data_{i}.csv" for i in range(1, 6)]
meas = {"recordings": []}
for export in exports:
    with export.open(encoding="latin-1", newline="") as stream:
        header = next(line for line in csv.reader(stream) if "Time(sec)" in line)
    if [label.strip() for label in header[5:]] != ["oxyHb"] * 40:
        raise ValueError("Expected 40 oxyHb columns in each export")
    meas["recordings"].append({"format": "generic:csv", "path": export.name,
                               "why": "Time(sec)", "fp": None})
if exports[-1].read_bytes() != exports[-2].read_bytes():
    raise ValueError("Expected identical fourth and fifth files in Dryad v4")
C.load_plan = lambda pid: plan
C.load_row = lambda cid: row
C.load_measure = lambda cid: meas
argv = ['--id', a.id, '--out', a.out, '--work', a.work, '--commit', a.commit, '--limit', '0']
if a.config and os.path.exists(a.config):
    argv += ['--config', a.config]
sys.exit(C.main(argv))
