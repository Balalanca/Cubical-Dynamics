"""Count each legal transformation once, using integer arithmetic throughout."""

from collections import Counter
from fractions import Fraction
from math import factorial, gcd, lcm, prod

GROUP_SIZE = factorial(8) * factorial(12) * 3**7 * 2**10


def integer_partitions(n: int):
    """Yield the partitions of n as nonincreasing tuples."""
    if n < 0:
        raise ValueError("n must be nonnegative")

    def generate(remaining, bound):
        if remaining == 0:
            yield ()
            return
        for first in range(min(remaining, bound), 0, -1):
            for tail in generate(remaining - first, first):
                yield (first,) + tail

    yield from generate(n, n)


def type_size(parts: tuple[int, ...]) -> int:
    """Count labelled permutations with the given positive cycle lengths."""
    if any(j <= 0 for j in parts):
        raise ValueError("Cycle lengths must be positive")
    repeats = Counter(parts)
    divisor = prod(j**count * factorial(count) for j, count in repeats.items())
    return factorial(sum(parts)) // divisor


def orientation_periods(parts, modulus):
    """Count legal orientations by period for one fixed labelled permutation."""
    counts = Counter({(0, 1): 1})
    processed = 0
    for length in parts:
        updated = Counter()
        weight = modulus ** (length - 1)
        for (residue, period), ways in counts.items():
            for r in range(modulus):
                cycle_period = length * modulus // gcd(modulus, r)
                key = ((residue + r) % modulus, lcm(period, cycle_period))
                updated[key] += ways * weight
        counts = updated
        processed += length
        # Before the final filter, every individual shift assignment is present.
        assert sum(counts.values()) == modulus**processed
    return Counter({d: ways for (s, d), ways in counts.items() if s == 0})


def by_parity(n: int, modulus: int) -> list[Counter]:
    """Return even and odd period counts for one family of pieces."""
    if modulus not in (2, 3):
        raise ValueError("Expected flip or twist modulus")
    groups = [Counter(), Counter()]  # 0 even, 1 odd
    for parts in integer_partitions(n):
        parity = (n - len(parts)) % 2
        for d, count in orientation_periods(parts, modulus).items():
            groups[parity][d] += type_size(parts) * count
    return groups


def distribution() -> tuple[Counter, Counter]:
    """Combine the two families only within equal sign classes."""
    corners, edges = by_parity(8, 3), by_parity(12, 2)
    result = (Counter(), Counter())
    for j in (0, 1):
        for a, x in corners[j].items():
            for b, y in edges[j].items():
                result[j][lcm(a, b)] += x * y
    return result


def moments(counts: dict[int, int]) -> tuple[Fraction, Fraction]:
    """Return exact population mean and variance of a frequency table."""
    n = sum(counts.values())
    if n <= 0 or any(v < 0 for v in counts.values()):
        raise ValueError("Invalid masses")
    mean = Fraction(sum(d * c for d, c in counts.items()), n)
    return mean, sum(c * (d - mean) ** 2 for d, c in counts.items()) / n
