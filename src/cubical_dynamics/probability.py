"""Uniform words and words excluding consecutive turns of the same face."""

from collections import Counter
from fractions import Fraction
from itertools import product

import numpy as np

from .cube import ALL_MOVES
from .orders import permutation_order

FACES = ("U", "D", "L", "R", "F", "B")
SUFFIXES = ("", "2", "'")
MOVES = tuple(f + s for f in FACES for s in SUFFIXES)
MODELS = ("independent", "different_face")


def word_count(n, model):
    """Number of admissible words of exactly n moves."""
    if isinstance(n, bool) or not isinstance(n, (int, np.integer)) or n < 0:
        raise ValueError("Length must be a nonnegative integer")
    if model not in MODELS:
        raise ValueError("Unknown model")
    n = int(n)  # Keep large counts in arbitrary-precision Python integers.
    if n == 0:
        return 1
    return 18**n if model == "independent" else 18 * 15 ** (n - 1)


def word_probability(word, model):
    """Exact probability of a tuple of standard move tokens at its own length."""
    count = word_count(len(word), model)
    if any(move not in MOVES for move in word):
        raise ValueError("Expected standard move tokens")
    if model == "different_face" and any(a[0] == b[0] for a, b in zip(word, word[1:])):
        return Fraction(0)
    return Fraction(1, count)


FOLLOWING = {f: tuple(s for s in MOVES if s[0] != f) for f in FACES}


def sample_word(n, model, rng):
    """Draw one length-n word using a supplied NumPy Generator."""
    if isinstance(n, bool) or not isinstance(n, (int, np.integer)) or n < 0:
        raise ValueError("Length must be a nonnegative integer")
    if model not in MODELS:
        raise ValueError("Unknown model")
    word = []
    for _ in range(n):
        choices = MOVES
        if model == "different_face" and word:
            choices = FOLLOWING[word[-1][0]]
        word.append(choices[int(rng.integers(len(choices)))])
    return tuple(word)


def exact_different_face(n):
    if n < 1:
        raise ValueError("This reduction requires a first move")
    counts = Counter()

    def extend(mapping, face, remaining):
        if remaining == 0:
            counts[permutation_order(mapping)] += len(FACES)
            return
        for token in FOLLOWING[face]:
            extend(ALL_MOVES[token][mapping], token[0], remaining - 1)

    for suffix in SUFFIXES:
        extend(ALL_MOVES["U" + suffix], "U", n - 1)
    assert sum(counts.values()) == word_count(n, "different_face")
    return counts


def short_counts(n: int, model: str) -> Counter:
    """Enumerate all words of length <=5, reducing Model B by face symmetry."""
    word_count(n, model)
    if n > 5:
        raise ValueError("Short enumeration is limited to five moves")
    if n and model == "different_face":
        return exact_different_face(n)
    out = Counter()
    for word in product(MOVES, repeat=n):
        p = np.arange(54)
        for s in word:
            p = ALL_MOVES[s][p]
        out[permutation_order(p)] += 1
    return out
