"""Cayley graph walks and the exact single-sticker projection from Notebook 07."""

from itertools import product

import numpy as np

from .cube import ALL_MOVES, IDENTITY

QTM = tuple(f + s for f in "RLUDFB" for s in ("", "'"))
HTM = QTM + tuple(f + "2" for f in "RLUDFB")


def step(g, move):
    return ALL_MOVES[move][g]


def choices(moves, model, last=None):
    if model not in ("A", "B"):
        raise ValueError("Choose A or B")
    return tuple(s for s in moves if model == "A" or s[0] != last)


def walk(n, moves, model, rng):
    if n < 0:
        raise ValueError("Length must be nonnegative")
    word, path = [], [IDENTITY.copy()]
    last = None
    for _ in range(n):
        options = choices(moves, model, last)
        s = options[rng.integers(len(options))]
        word.append(s)
        path.append(step(path[-1], s))
        last = s[0]
    return word, path


faces7 = tuple("RLUDFB")
positions = {0}
while True:
    expanded = positions | {int(ALL_MOVES[s][i]) for i in positions for s in HTM}
    if positions == expanded:
        break
    positions = expanded
assert len(positions) == 24


def sticker_chain(moves, model):
    memory = faces7 if model == "B" else (None,)
    states = list(product(sorted(positions), memory))
    index = {x: i for i, x in enumerate(states)}
    P = np.zeros((len(states), len(states)))

    def fill(v, pos, last):
        options = choices(moves, model, last)
        for s in options:
            j = index[int(ALL_MOVES[s][pos]), s[0] if model == "B" else None]
            v[j] += 1 / len(options)  # several moves may leave the sticker fixed

    for i, (pos, last) in enumerate(states):
        fill(P[i], pos, last)
    first = np.zeros(len(states))
    fill(first, 0, None)
    u = np.full(len(states), 1 / len(states))
    assert np.allclose(P.sum(1), 1) and np.allclose(P.sum(0), 1)
    assert np.allclose(u @ P, u) and np.isclose(first.sum(), 1)
    return P, first, u


def tv(p, q):
    return np.abs(p - q).sum(axis=-1) / 2
