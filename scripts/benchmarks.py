"""Extract the archived timing panel, keeping hardware-dependent measurements separate."""

import csv
import re
from pathlib import Path

import nbformat

root = Path(__file__).resolve().parents[1]
book = nbformat.read(next((root / "notebooks").glob("03_*.ipynb")), as_version=4)
text = "\n".join(
    o.text
    for c in book.cells
    if c.cell_type == "code"
    for o in c.outputs
    if "text" in o
)
rows = re.findall(
    r"(?m)^(Identity map|RU map|2 tokens|402 tokens)\s+brute / LCM = ([\d.]+)", text
)
assert len(rows) == 4
with (root / "results/benchmarks.csv").open("w", newline="", encoding="utf8") as file:
    writer = csv.writer(file, lineterminator="\n")
    writer.writerow(["case", "replay_over_lcm"])
    writer.writerows(rows)
