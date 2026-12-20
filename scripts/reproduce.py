"""Regenerate project tables from exact algorithms and the investigative notebooks."""

import argparse
import csv
import json
from fractions import Fraction
from math import lcm, sqrt

from run_notebooks import ROOT, execute
from verify_counts import frequencies

from cubical_dynamics.enumeration import GROUP_SIZE, distribution, moments


def table(name, header, rows):
    with (ROOT / name).open("w", encoding="utf8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header.split())
        writer.writerows(rows)


def exact():
    even, odd = distribution()
    total = even + odd
    assert total == frequencies()
    n = sum(total.values())
    assert n == GROUP_SIZE and sum(even.values()) == sum(odd.values()) == n // 2
    table("data/order_counts.csv", "order group_elements", sorted(total.items()))
    table(
        "results/order_laws.csv",
        "order even_count odd_count probability",
        [(d, even[d], odd[d], str(Fraction(total[d], n))) for d in sorted(total)],
    )
    mean, var = moments(total)
    median = next(
        d for d in sorted(total) if 2 * sum(v for k, v in total.items() if k <= d) >= n
    )
    tv = Fraction(sum(abs(even[d] - odd[d]) for d in total), n)
    summary = dict(
        size=str(n),
        orders=len(total),
        maximum=max(total),
        exponent=lcm(*total),
        mean=str(mean),
        variance=str(var),
        sd=sqrt(var),
        median=median,
        mode=max(total, key=total.get),
        even_mean=str(moments(even)[0]),
        odd_mean=str(moments(odd)[0]),
        parity_tv=str(tv),
    )
    (ROOT / "results/moments.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf8"
    )
    print(summary)


def experiment():
    a = execute(6)
    rows = []

    def record(model, n, rep, row):
        p = row["pmf"][a["support"]]
        rows.append(
            [
                "AB"[a["MODEL_CODE"][model]],
                n,
                rep,
                a["TRIALS"],
                *[f"{row[k]:.9f}" for k in ("mean", "variance", "se")],
                f"{a['tv_distance'](p, a['q']):.9f}",
            ]
        )

    for (model, n), row in sorted(a["stats"].items()):
        record(model, n, 0, row)
    for args in a["replicate_rows"]:
        record(*args)
    assert sum(r[3] for r in rows) == 580000
    table("results/words.csv", "model moves replicate trials mean variance se tv", rows)
    table(
        "results/short.csv",
        "moves order words",
        [(n, d, v) for n, c in a["short_B"].items() for d, v in sorted(c.items())],
    )
    b = execute(7)
    rows = []
    for (m, model), series in b["samples7"].items():
        for n, p in series.items():
            ref = b["q"] if m == "HTM" else b["limits"][n % 2]
            rows.append(
                [
                    m,
                    model,
                    n,
                    b["N7"],
                    f"{p @ b['support']:.8f}",
                    f"{b['tv'](p, b['q']):.9f}",
                    f"{b['tv'](p, ref):.9f}",
                ]
            )
    assert len(b["samples7"]) * b["N7"] == 40000 and sum(r[3] for r in rows) == 360000
    table(
        "results/walks.csv", "metric model moves paths mean tv_uniform tv_limit", rows
    )
    table(
        "results/noise.csv",
        "experiment target low high",
        [[6, "uniform", a["low"], a["high"]]]
        + [[7, k, *v] for k, v in b["bands"].items()],
    )
    table(
        "results/sticker.csv",
        "metric model moves tv",
        [
            (m, k, i, f"{x:.12g}")
            for (m, k), v in b["sticker_tv"].items()
            for i, x in enumerate(v)
        ],
    )


def search():
    ns = execute(8)
    a, b = ns["best"]["HTM"], ns["best"]["QTM"]
    assert set(a) == set(b) == set(frequencies())
    table(
        "results/witnesses.csv",
        "order htm_length htm_word qtm_length qtm_word",
        [(d, len(a[d]), " ".join(a[d]), len(b[d]), " ".join(b[d])) for d in sorted(a)],
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["exact", "experiment", "search", "all"])
    mode = parser.parse_args().mode
    for func in (exact, experiment, search):
        if mode in (func.__name__, "all"):
            func()
