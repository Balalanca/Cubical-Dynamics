"""Ordered slots and reachability for labelled states (Notebooks 03–04)."""

import numpy as np

from .cube import S0, centres, require_permutation

CORNER_NAMES = ("UFR", "UFL", "UBL", "UBR", "DFR", "DFL", "DBL", "DBR")
CORNERS = np.array(
    [
        [8, 27, 38],
        [6, 36, 20],
        [0, 18, 47],
        [2, 45, 29],
        [11, 44, 33],
        [9, 26, 42],
        [15, 53, 24],
        [17, 35, 51],
    ]
)
EDGE_NAMES = ("UR", "UF", "UL", "UB", "DR", "DF", "DL", "DB", "FR", "FL", "BL", "BR")
EDGES = np.array(
    [
        [5, 28],
        [7, 37],
        [3, 19],
        [1, 46],
        [14, 34],
        [10, 43],
        [12, 25],
        [16, 52],
        [41, 30],
        [39, 23],
        [50, 21],
        [48, 32],
    ]
)


def read_pieces(S: np.ndarray, slots: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Find the piece and right shift at each slot of one type."""
    lookup = {frozenset(row): i for i, row in enumerate(slots)}
    position = np.empty(len(slots), dtype=int)
    orientation = np.empty(len(slots), dtype=int)
    for j, row in enumerate(slots):
        observed = S[row]
        piece = lookup.get(frozenset(observed))
        if piece is None:
            raise ValueError(f"Split or mixed piece at slot {j}")
        home = slots[piece]
        shift = observed.tolist().index(home[0])
        if not np.array_equal(observed, np.roll(home, shift)):
            raise ValueError(f"Reflected corner at slot {j}")
        position[j] = piece
        orientation[j] = shift
    return position, orientation


def stickers_to_cubies(S: np.ndarray) -> tuple[np.ndarray, ...]:
    """Read a labelled state as (corner IDs, twists, edge IDs, flips)."""
    require_permutation(S)
    if S.shape != (54,) or not np.array_equal(S[centres], centres):
        raise ValueError("Expected 54 sticker labels with fixed centres")
    cp, co = read_pieces(S, CORNERS)
    ep, eo = read_pieces(S, EDGES)
    return cp, co, ep, eo


def cubies_to_stickers(
    cp: np.ndarray, co: np.ndarray, ep: np.ndarray, eo: np.ndarray
) -> np.ndarray:
    """Rebuild sticker labels without testing global cube reachability."""
    S = S0.copy()
    for slots, pieces, shifts in [(CORNERS, cp, co), (EDGES, ep, eo)]:
        count, width = slots.shape
        require_permutation(pieces)
        if pieces.shape != (count,):
            raise ValueError("Wrong number of pieces")
        if (
            not isinstance(shifts, np.ndarray)
            or shifts.shape != (count,)
            or shifts.dtype.kind not in "iu"
            or np.any(shifts < 0)
            or np.any(shifts >= width)
        ):
            raise ValueError("Invalid orientation array")
        for row, piece, shift in zip(slots, pieces, shifts):
            S[row] = np.roll(slots[piece], int(shift))
    return S


def parity(p: np.ndarray) -> int:
    """Return inversion count modulo two for a permutation."""
    require_permutation(p)
    return sum(int(x > y) for i, x in enumerate(p) for y in p[i + 1 :]) % 2


def legal(state: np.ndarray) -> bool:
    """Check piece integrity, orientation sums and joint parity in O(n²)."""
    try:
        cp, co, ep, eo = stickers_to_cubies(state)
    except ValueError:
        return False
    return bool(co.sum() % 3 == 0 and eo.sum() % 2 == 0 and parity(cp) == parity(ep))


def cubie_order(state: np.ndarray) -> int:
    """LCM of oriented transit periods, computed from destination-to-piece IDs."""
    from math import gcd, lcm

    if not legal(state):
        raise ValueError("Unreachable labelled state")
    cp, co, ep, eo = stickers_to_cubies(state)
    result = 1
    for p, o, m in ((cp, co, 3), (ep, eo, 2)):
        seen = set()
        for i in range(len(p)):
            if i in seen:
                continue
            shift = length = 0
            while i not in seen:
                seen.add(i)
                shift += int(o[i])
                length += 1
                i = int(p[i])
            result = lcm(result, length * m // gcd(m, shift))
    return result
