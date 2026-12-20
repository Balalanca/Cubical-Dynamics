"""Build five paired figures from the full archived tables. No stochastic draws."""

import csv
from fractions import Fraction
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    with (ROOT / "results" / f"{name}.csv").open(encoding="utf8") as f:
        return list(csv.DictReader(f))


teal, orange, ink, muted = "#007469", "#B94B24", "#162E47", "#536F87"
plt.rcParams.update(
    {
        "font.size": 10,
        "font.family": "DejaVu Sans",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#A1B3C1",
        "axes.labelcolor": ink,
        "text.color": ink,
        "xtick.color": ink,
        "ytick.color": ink,
        "legend.frameon": False,
        "legend.fontsize": 9,
        "pdf.fonttype": 42,
        "axes.axisbelow": True,
        "axes.titleweight": "bold",
        "axes.titlesize": 12,
        "axes.titlelocation": "left",
        "axes.titlepad": 12,
        "lines.linewidth": 1.9,
        "lines.markersize": 4,
    }
)


def pair(left, right):
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.35), layout="constrained")
    for ax, t in zip((a, b), (left, right)):
        ax.set_title(t)
        ax.grid(axis="y", color="#DDE6EB", lw=0.65)
        ax.tick_params(length=3, pad=5)
    return fig, a, b


def save(fig, name):
    for fmt in ("pdf", "png"):
        fig.savefig(
            ROOT / "figures" / f"{name}.{fmt}",
            dpi=300,
            metadata={"CreationDate": None, "ModDate": None} if fmt == "pdf" else {},
        )
    plt.close(fig)


def column(rows, k):
    return np.array([float(r[k]) for r in rows])


law = read("order_laws")
d = column(law, "order")
p = np.array([float(Fraction(r["probability"])) for r in law])
assert len(d) == 73 and np.isclose(p.sum(), 1)
fig, a, b = pair("A   All 73 orders", "B   Ten most frequent orders")
a.scatter(d, p, s=23, color=teal)
a.set(
    xscale="log",
    yscale="log",
    xlabel="Order (log scale)",
    ylabel="Probability (log scale)",
    ylim=(1e-21, 1),
)
a.set_xticks([1, 5, 11, 60, 210, 1260], [1, 5, 11, 60, 210, 1260])
for t, offset in [(1, (7, 2)), (11, (6, -10)), (1260, (-39, -17))]:
    a.annotate(str(t), (t, p[d == t][0]), xytext=offset, textcoords="offset points")
idx = p.argsort()[-10:]
bars = b.barh(range(10), p[idx], color=[muted] * 9 + [teal], height=0.68)
b.set_yticks(range(10), d[idx].astype(int))
b.set(xlabel="Share of legal configurations", ylabel="Order", xlim=(0, 0.118))
b.xaxis.set_major_formatter(PercentFormatter(1, 0))
b.bar_label(bars, labels=[f"{x:.2%}" for x in p[idx]], padding=4, fontsize=9)
save(fig, "01-orders")

words = read("words")
assert len(words) == 58
fig, a, b = pair("A   Expected order", "B   Sample standard deviation")
for m, color, mark in [("A", teal, "o"), ("B", orange, "s")]:
    rows = [r for r in words if r["model"] == m and r["replicate"] == "0"]
    x = column(rows, "moves")
    a.errorbar(
        x,
        column(rows, "mean"),
        yerr=1.96 * column(rows, "se"),
        color=color,
        marker=mark,
        capsize=2,
        label="Model " + m,
    )
    b.plot(
        x,
        np.sqrt(column(rows, "variance")),
        marker=mark,
        color=color,
        label="Model " + m,
    )
for ax, y in zip((a, b), (p @ d, np.sqrt(p @ ((d - p @ d) ** 2)))):
    ax.axhline(y, color=ink, ls=":", label="Uniform cube")
    ax.set_xscale("symlog", linthresh=5)
    ax.set_xticks([0, 2, 4, 7, 15, 35, 100], [0, 2, 4, 7, 15, 35, 100])
    ax.set(
        xlabel="HTM moves (log scale above 5)", ylabel="Repetitions", ylim=(0, 1.22 * y)
    )
    ax.legend(loc="lower right")
short = read("short")
for n in (4, 5):
    rows = [r for r in short if int(r["moves"]) == n]
    y = np.average(column(rows, "order"), weights=column(rows, "words"))
    a.scatter(n, y, marker="D", color=ink, s=21, zorder=6)
save(fig, "02-moments")

fig, a, b = pair(
    "A   Distance of the HTM order law", "B   A sticker can look uniform early"
)
band = next(r for r in read("noise") if r["experiment"] == "6")
a.axhspan(
    float(band["low"]), float(band["high"]), color="#DAE4EB", label="95% sampling range"
)
for m, color, mark in [("A", teal, "o"), ("B", orange, "s")]:
    rows = [r for r in words if r["model"] == m and r["replicate"] == "0"]
    a.semilogy(
        column(rows, "moves"),
        column(rows, "tv"),
        marker=mark,
        color=color,
        label="Model " + m,
    )
    rows = [
        r
        for r in read("sticker")
        if r["metric"] == "HTM" and r["model"] == m and int(r["moves"]) <= 19
    ]
    x = column(rows, "moves")
    b.plot(x, column(rows, "tv"), color=color, marker=mark, label=f"Sticker {m}")
    bound = [
        max(
            0,
            1
            - (1 if n == 0 else 18 * (18 if m == "A" else 15) ** (int(n) - 1))
            / sum(int(r["even_count"]) + int(r["odd_count"]) for r in law),
        )
        for n in x
    ]
    b.plot(x, bound, ls="--", color=color, label=f"State lower bound {m}")
a.set_xscale("symlog", linthresh=5)
a.set_xticks([0, 2, 4, 7, 15, 35, 100], [0, 2, 4, 7, 15, 35, 100])
a.set(
    xlabel="HTM moves (log scale above 5)",
    ylabel="TV to uniform order law (log scale)",
    ylim=(0.012, 1.4),
)
a.legend(loc="center left")
b.set(
    xlabel="HTM moves from solved",
    ylabel="TV to respective uniform law",
    ylim=(-0.035, 1.06),
)
b.legend(loc="center", fontsize=8)
save(fig, "03-distances")

fig, a, b = pair("A   Largest parity differences", "B   Order after 99 and 100 moves")
laws = np.array([column(law, k) for k in ("even_count", "odd_count")])
laws /= laws.sum(axis=1)[:, None]
idx = np.argsort(np.abs(laws[0] - laws[1]))[-8:]
for i, color in enumerate([teal, orange]):
    a.barh(
        np.arange(8) + (0.18 if i else -0.18),
        laws[i, idx],
        height=0.35,
        color=color,
        label=["Even corners", "Odd corners"][i],
    )
a.set_yticks(range(8), d[idx].astype(int))
a.xaxis.set_major_formatter(PercentFormatter(1, 0))
a.set(
    xlabel="Conditional probability",
    ylabel="Order",
    xlim=(0, laws[:, idx].max() * 1.25),
)
a.legend(loc="lower right", fontsize=8)
for i, (metric, m) in enumerate(
    [("QTM", "A"), ("QTM", "B"), ("HTM", "A"), ("HTM", "B")]
):
    rows = [
        r
        for r in read("walks")
        if r["metric"] == metric and r["model"] == m and int(r["moves"]) >= 99
    ]
    for j, color in enumerate([orange, teal]):
        x = i + (j - 0.5) * 0.34
        b.bar(
            x,
            float(rows[j]["mean"]),
            width=0.30,
            color=color,
            label=str(j + 99) + " moves" if i == 0 else None,
        )
        y = laws[1 - j] @ d if metric == "QTM" else p @ d
        b.plot(
            [x - 0.15, x + 0.15],
            [y, y],
            color=ink,
            lw=2.3,
            label="Limit" if not i + j else None,
        )
b.set_xticks(range(4), ["QTM A", "QTM B", "HTM A", "HTM B"])
b.set(ylabel="Mean order (repetitions)", ylim=(0, 191))
b.legend(ncol=3, loc="upper center", fontsize=8, columnspacing=0.8, handlelength=1.4)
save(fig, "04-parity")

cat = read("witnesses")
assert len(cat) == 73
h, q = [column(cat, k).astype(int) for k in ("htm_length", "qtm_length")]
fig, axes = plt.subplots(1, 3, figsize=(11, 6), layout="constrained")
for j, ax in enumerate(axes):
    ix = np.arange(j * 25, min((j + 1) * 25, 73))
    y = np.arange(len(ix))
    ax.hlines(y, h[ix], q[ix], color=muted, lw=2)
    ax.scatter(h[ix], y, s=40, marker="o", color=teal, label="HTM")
    ax.scatter(q[ix], y, s=32, marker="|", linewidths=2, color=orange, label="QTM")
    ax.set_yticks(y, d[ix].astype(int), fontsize=8)
    ax.set_xticks(range(0, 11, 2))
    ax.set(xlim=(-0.5, 10.5), ylim=(24.6, -0.6), xlabel="Minimum moves", ylabel="Order")
    ax.grid(axis="x", color="#DDE6EB")
fig.suptitle(
    "Shortest sequences by target order       ● HTM     | QTM",
    fontsize=13,
    fontweight="bold",
)
save(fig, "05-lengths")
fig, a, b = pair("A   How many targets first appear?", "B   Extra quarter-turns needed")
for x, color, offset, name in [(h, teal, -0.19, "HTM"), (q, orange, 0.19, "QTM")]:
    a.bar(np.arange(11) + offset, np.bincount(x), width=0.37, color=color, label=name)
a.set(xticks=range(11), xlabel="Minimum moves", ylabel="Number of orders")
a.legend()
bars = b.bar(range(3), np.bincount(q - h), color=[ink, teal, orange], width=0.55)
b.bar_label(bars, padding=4)
b.set(
    xticks=range(3),
    xlabel="QTM minimum minus HTM minimum",
    ylabel="Number of orders",
    ylim=(0, 43),
)
save(fig, "06-gaps")
