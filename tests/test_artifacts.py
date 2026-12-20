"""Check exported evidence independently of the notebook execution state."""

import csv
import json
from fractions import Fraction
from pathlib import Path

import nbformat
import pytest

ROOT = Path(__file__).resolve().parents[1]


def records(name):
    with (ROOT / "results" / (name + ".csv")).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def test_short_drop():
    rows = records("short")
    means = {}
    for n in range(3, 6):
        h = {int(r["order"]): int(r["words"]) for r in rows if int(r["moves"]) == n}
        assert sum(h.values()) == 18 * 15 ** (n - 1)
        means[n] = Fraction(sum(k * v for k, v in h.items()), sum(h.values()))
    assert h[1260] == 480
    assert means[5] - means[4] == Fraction(-207337, 50625)


def test_sampling_design():
    words, walks = records("words"), records("walks")
    assert len(words) == 58 and sum(int(r["trials"]) for r in words) == 580000
    assert len(walks) == 36 and sum(int(r["paths"]) for r in walks) == 360000
    for m in ["HTM", "QTM"]:
        for model in "AB":
            series = [r for r in walks if r["metric"] == m and r["model"] == model]
            assert [int(r["moves"]) for r in series] == [
                2,
                6,
                8,
                10,
                12,
                25,
                50,
                99,
                100,
            ]
            assert all(int(r["paths"]) == 10000 for r in series)
            assert all(0 <= float(r["tv_limit"]) <= 1 for r in series)


def test_moments():
    s = json.loads((ROOT / "results/moments.json").read_text())
    p = {int(r["order"]): Fraction(r["probability"]) for r in records("order_laws")}
    mu = sum(d * q for d, q in p.items())
    assert sum(p.values()) == 1 and mu == Fraction(s["mean"])
    assert sum(q * (d - mu) ** 2 for d, q in p.items()) == Fraction(s["variance"])
    assert s["median"] == 70 and s["mode"] == max(p, key=p.get) == 60
    assert s["exponent"] == 55440


@pytest.mark.parametrize("n", range(1, 10))
def test_notebook(n):
    (path,) = (ROOT / "notebooks").glob(f"{n:02}_*.ipynb")
    book = nbformat.read(path, as_version=4)
    nbformat.validate(book)
    for c in book.cells:
        assert "drive.mount(" not in c.source
        if c.cell_type == "code":
            compile(c.source, path.name, "exec")
            assert all(o.output_type != "error" for o in c.outputs)
