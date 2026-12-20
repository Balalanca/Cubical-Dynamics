"""Exact search tools. See Notebook 08 for proof of completeness and heuristic comparisons."""

import numpy as np

from .cube import ALL_MOVES, IDENTITY
from .cube import sequence_to_permutation as perm
from .orders import permutation_order as order
from .walks import HTM, QTM

metrics = {"HTM": HTM, "QTM": QTM}


def bfs(moves: tuple[str, ...], radius: int) -> tuple[dict, list[int]]:
    """First witness per order and number of vertices per layer. Memory grows exponentially."""
    if radius < 0:
        raise ValueError("Negative radius")
    seen = {IDENTITY.tobytes()}
    frontier = [(IDENTITY, ())]
    best = {1: ()}
    sizes = [1]
    for depth in range(1, radius + 1):
        following = []
        for p, w in frontier:
            for s in moves:
                h = ALL_MOVES[s][p]
                key = h.tobytes()
                if key in seen:
                    continue
                seen.add(key)
                candidate = w + (s,)
                best.setdefault(order(h), candidate)
                following.append((h, candidate))
        sizes.append(len(following))
        frontier = following
    return best, sizes


def first_return(w, limit):
    p = perm(w)
    g = IDENTITY.copy()
    for i in range(1, limit + 1):
        g = p[g]
        if np.array_equal(g, IDENTITY):
            return i
    return None


def verify_witness(word: tuple[str, ...], metric: str, target: int) -> bool:
    """Check legal tokens and the least positive period. Minimal length needs a separate search."""
    return (
        target > 0
        and set(word) <= set(metrics[metric])
        and first_return(word, target) == target
    )
