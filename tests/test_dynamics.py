"""Regression tests. All reference values are independent of the functions under test."""

import csv
from fractions import Fraction
from itertools import product
from math import factorial, lcm, sqrt
from pathlib import Path

import numpy as np
import pytest

from cubical_dynamics import cube as c
from cubical_dynamics import cubies as pieces
from cubical_dynamics import enumeration as e
from cubical_dynamics.optimisation import bfs, verify_witness
from cubical_dynamics.orders import permutation_order, sequence_order
from cubical_dynamics.probability import (
    MODELS,
    MOVES,
    sample_word,
    short_counts,
    word_count,
    word_probability,
)
from cubical_dynamics.walks import HTM, QTM, sticker_chain, tv, walk

ROOT = Path(__file__).resolve().parents[1]


def rows(name):
    with (ROOT / name).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


@pytest.mark.parametrize("s", HTM)
def test_face(s):
    p = c.ALL_MOVES[s]
    assert c.is_valid_permutation(p)
    assert permutation_order(p) == (2 if s.endswith("2") else 4)
    assert np.array_equal(c.invert_permutation(p), c.ALL_MOVES[c.invert_move(s)])
    assert np.array_equal(p[c.invert_permutation(p)], c.IDENTITY)


def test_convention():
    p = c.sequence_to_permutation("RU")
    assert sequence_order("") == 1 and permutation_order(p) == 105
    assert np.array_equal(p, c.ALL_MOVES["U"][c.ALL_MOVES["R"]])
    assert np.array_equal(c.apply_permutation(c.S0, p)[p], c.S0)
    assert sequence_order("R U U' R'") == 1
    assert not np.array_equal(p, c.sequence_to_permutation("UR"))
    for k in (-17, 0, 1, 7, 35, 105):
        assert np.array_equal(
            c.permutation_power(p, k), c.permutation_power_naive(p, k)
        )
    for bad in ([1, 1], [0.0, 1.0], [-1, 0]):
        with pytest.raises(ValueError):
            permutation_order(np.array(bad))
    with pytest.raises(ValueError):
        sequence_order("Rw")


def test_piece_round_trip():
    for w in [*HTM, "RU", "R U' R B' L2", "R F D B L R' D' R' U' L'"]:
        p = c.sequence_to_permutation(w)
        state = c.apply_permutation(c.S0, p)
        assert pieces.legal(state)
        assert pieces.cubie_order(state) == permutation_order(p)
        assert np.array_equal(
            pieces.cubies_to_stickers(*pieces.stickers_to_cubies(state)), state
        )


def test_unreachable():
    for j in range(4):
        parts = pieces.stickers_to_cubies(c.S0)
        if j % 2:
            parts[j][0] = 1
        else:
            parts[j][:2] = [1, 0]
        bad = pieces.cubies_to_stickers(*parts)
        assert not pieces.legal(bad)
        with pytest.raises(ValueError):
            pieces.cubie_order(bad)
    for pair in [[0, 18], [0, 1], [4, 13]]:
        s = c.S0.copy()
        s[pair] = s[pair[::-1]]
        assert not pieces.legal(s)


@pytest.mark.parametrize("n,m,k", [(8, 3, 22), (12, 2, 77)])
def test_types(n, m, k):
    parts = list(e.integer_partitions(n))
    assert len(set(parts)) == len(parts) == k
    assert sum(map(e.type_size, parts)) == factorial(n)
    for part in parts:
        assert sum(e.orientation_periods(part, m).values()) == m ** (n - 1)
    assert all(
        sum(x.values()) == factorial(n) // 2 * m ** (n - 1) for x in e.by_parity(n, m)
    )


def test_exact_laws():
    even, odd = e.distribution()
    h = even + odd
    assert h == {
        int(r["order"]): int(r["group_elements"]) for r in rows("data/order_counts.csv")
    }
    assert len(h) == 73 and sum(h.values()) == 43252003274489856000
    assert max(h) == 1260 and lcm(*h) == 55440 and max(h, key=h.get) == 60
    assert h[1260] * 840 == e.GROUP_SIZE and h[11] == 12 * factorial(10) * 2**10
    assert all(d % 2 == 0 for d in odd)
    assert (
        sum(h[d] for d in h if d < 70) * 2
        < e.GROUP_SIZE
        <= 2 * sum(h[d] for d in h if d <= 70)
    )
    u, v = e.moments(h)
    assert float(u) == pytest.approx(120.752481534, abs=1e-9)
    assert float(v) == pytest.approx(21606.42655, abs=0.00001)
    assert sqrt(v) == pytest.approx(146.99125, abs=0.00001)
    assert [float(e.moments(x)[0]) for x in (even, odd)] == pytest.approx(
        [152.3237, 89.1813], abs=0.0001
    )
    assert sum(abs(even[d] - odd[d]) for d in h) / e.GROUP_SIZE == pytest.approx(
        0.490911, abs=0.000001
    )
    law = rows("results/order_laws.csv")
    assert sum(Fraction(r["probability"]) for r in law) == 1
    for r in law:
        d = int(r["order"])
        assert (even[d], odd[d]) == (int(r["even_count"]), int(r["odd_count"]))
        assert Fraction(r["probability"]) == Fraction(h[d], e.GROUP_SIZE)


@pytest.mark.parametrize("model", MODELS)
def test_short(model):
    assert sum(word_probability(w, model) for w in product(MOVES, repeat=2)) == 1
    h = short_counts(2, model)
    assert sum(h.values()) == word_count(2, model)
    assert h[1] == (18 if model == MODELS[0] else 0)
    a, b = [sample_word(100, model, np.random.default_rng(42)) for _ in range(2)]
    assert a == b and word_probability(a, model) > 0


@pytest.mark.parametrize("moves", [QTM, HTM])
@pytest.mark.parametrize("model", ["A", "B"])
def test_walk(moves, model):
    P, first, u = sticker_chain(moves, model)
    assert np.min(P) >= 0 and np.isclose(first.sum(), 1)
    assert (
        np.allclose(P.sum(1), 1) and np.allclose(P.sum(0), 1) and tv(u @ P, u) < 1e-12
    )
    w, path = walk(25, moves, model, np.random.default_rng(3))
    if model == "B":
        assert all(s[0] != t[0] for s, t in zip(w, w[1:]))
    for i, p in enumerate(path):
        cp, _, _, _ = pieces.stickers_to_cubies(np.argsort(p))
        assert pieces.parity(cp) == sum(s in QTM for s in w[:i]) % 2


def test_period_witnesses():
    loop = ["U", "D", "U'", "D'"]
    for w in (loop, ["R", "U"] * 105, ["R"] + loop + ["R"] + loop + ["R2"] + loop):
        assert sequence_order(w) == 1
        assert all(s[0] != t[0] for s, t in zip(w, w[1:] + w[:1]))


def test_catalogue():
    table = rows("results/witnesses.csv")
    assert len(table) == 73
    assert {int(r["order"]) for r in table} == set(
        e.distribution()[0] + e.distribution()[1]
    )
    for m, moves, sizes in [
        ("htm", HTM, [1, 18, 243, 3240]),
        ("qtm", QTM, [1, 12, 114, 1068]),
    ]:
        small, layer = bfs(moves, 3)
        assert layer == sizes
        for r in table:
            d = int(r["order"])
            w = tuple(r[m + "_word"].split())
            assert len(w) == int(r[m + "_length"])
            assert verify_witness(w, m.upper(), d) and sequence_order(w) == d
            assert (d in small) == (len(w) <= 3)
            if d in small:
                assert len(small[d]) == len(w)
            if d == 1260:
                assert len(w) == (5 if m == "htm" else 6)
            if d == 11:
                assert len(w) == 10
