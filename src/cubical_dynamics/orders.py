"""Cycle decomposition and first positive return (Notebook 03)."""

from math import gcd

import numpy as np

from .cube import require_permutation, sequence_to_permutation


def disjoint_cycles(P: np.ndarray) -> list[tuple[int, ...]]:
    """Return forward cycles in order of least element, including fixed points."""
    require_permutation(P)
    visited = np.zeros(len(P), dtype=bool)
    cycles = []

    for start in range(len(P)):
        if visited[start]:
            continue
        cycle = []
        i = start
        while not visited[i]:
            cycle.append(i)
            visited[i] = True
            i = int(P[i])
        cycles.append(tuple(cycle))

    return cycles


def permutation_order(P: np.ndarray) -> int:
    """Return the least positive k for which the forward map P^k is identity."""
    order = 1
    for cycle in disjoint_cycles(P):
        length = len(cycle)
        order = (order // gcd(order, length)) * length
    return order


def sequence_order(sequence: str | list[str] | tuple[str, ...]) -> int:
    """Count repetitions of the whole word, executed from left to right."""
    return permutation_order(sequence_to_permutation(sequence))
