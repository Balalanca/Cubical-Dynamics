"""Reproduce the exact group-element counts via fixed powers (Notebook 05)."""

import csv
from collections import Counter
from math import factorial, prod
from pathlib import Path


def partitions(n, bound):
    if n == 0:
        yield ()
        return
    for j in range(min(n, bound), 0, -1):
        for rest in partitions(n - j, j):
            yield (j,) + rest


def fixed_powers(n, modulus, t):
    """Count oriented family maps whose t-th power is identity, by sign."""
    totals = Counter()
    for parts in partitions(n, n):
        if any(t % j for j in parts):
            continue
        divisor = prod(j**k * factorial(k) for j, k in Counter(parts).items())
        free = sum(t % (modulus * j) == 0 for j in parts)
        choices = modulus ** (n - len(parts) + max(0, free - 1))
        totals[(-1) ** (n - len(parts))] += factorial(n) // divisor * choices
    return totals


def frequencies():
    counts = {}
    for t in range(1, 1261):
        corners = fixed_powers(8, 3, t)
        edges = fixed_powers(12, 2, t)
        returns = sum(corners[s] * edges[s] for s in (1, -1))
        exact = returns - sum(v for d, v in counts.items() if t % d == 0)
        assert exact >= 0
        if exact:
            counts[t] = exact
    return counts


if __name__ == "__main__":
    counts = frequencies()
    assert len(counts) == 73 and counts[1] == 1
    assert sum(counts.values()) == factorial(8) * factorial(12) * 3**7 * 2**10
    assert max(counts, key=counts.get) == 60 and counts[60] == 4199961633799421952
    assert counts[1260] == 51490480088678400
    path = Path(__file__).resolve().parents[1] / "data" / "order_counts.csv"
    with path.open(newline="") as src:
        actual = [(int(a), int(b)) for a, b in list(csv.reader(src))[1:]]
    if actual != sorted(counts.items()):
        raise ValueError("Stored counts disagree with fixed powers")
    print("Fixed powers independently verified all", len(counts), "orders")
