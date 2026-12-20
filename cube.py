r"""Forward sticker maps from 02_cube_representation.ipynb.

To refresh after a tested Phase 2 edit, run the following in Colab with
the saved notebook in the working directory. Upload the refreshed cube.py
to the project folder and restart any session that imported the old module.

import json
from pathlib import Path
book = json.loads(Path("02_cube_representation.ipynb").read_text())
source = {cell["metadata"]["id"]: "".join(cell["source"]).strip()
          for cell in book["cells"]}
ids = (1, 5, 6, 10, 15, 19, 21, 25, 30)
body = "\n\n\n".join(source[f"cube02cell{i:03}"] for i in ids)
compile(body, "cube.py", "exec")
header = Path('cube.py').read_text().split('# BEGIN DEFINITIONS\n', 1)[0]
Path("cube.py").write_text(header + '# BEGIN DEFINITIONS\n' + body + "\n")
"""

# BEGIN DEFINITIONS
import re
from itertools import combinations, product

import numpy as np

N_STICKERS = 54

S0 = np.arange(N_STICKERS)

FACE_INDEX = {
    "U": 0,
    "D": 1,
    "L": 2,
    "R": 3,
    "F": 4,
    "B": 5
}

IDENTITY = np.arange(N_STICKERS)
faces = S0.reshape(6, 3, 3)
centres = np.arange(4, N_STICKERS, 9)


def is_valid_permutation(P: np.ndarray) -> bool:
    '''Check for a one-dimensional integer bijection on 0 through n-1.'''
    if not isinstance(P, np.ndarray) or P.ndim != 1 or P.dtype.kind not in 'iu':
        return False
    n = len(P)
    if np.any(P >= n) or np.any(P < 0):
        return False
    seen = np.zeros(n, dtype=bool)
    seen[P] = True
    return bool(seen.all())


def require_permutation(P: np.ndarray) -> None:
    '''Reject invalid indices before indexing or scattering.'''
    if not is_valid_permutation(P):
        raise ValueError('Expected an integer permutation of 0 through n-1')


def integer(value: int, name: str) -> int:
    '''Accept integer scalars and exclude truth values.'''
    if isinstance(value, bool) or not isinstance(value, (int, np.integer)):
        raise TypeError(f'{name} must be an integer')
    return int(value)


def permutation_from_cycles(n: int, cycles: list[tuple[int, ...]]) -> np.ndarray:
    '''Build a forward map from nonempty, mutually disjoint cycles.'''
    n = integer(n, 'n')
    if n < 0:
        raise ValueError('Negative size')
    P = np.arange(n)
    used = np.zeros(n, dtype=bool)
    for cycle in cycles:
        if not isinstance(cycle, (list, tuple)) or not cycle:
            raise ValueError('Expected a nonempty list or tuple')
        indices = [integer(i, 'index') for i in cycle]
        for j, i in enumerate(indices):
            if not 0 <= i < n or used[i]:
                raise ValueError(f'Invalid or repeated position {i}')
            used[i] = True
            P[i] = indices[(j + 1) % len(indices)]
    return P


def apply_permutation(S: np.ndarray, P: np.ndarray) -> np.ndarray:
    '''Move each label to its destination without changing the input.'''
    require_permutation(S)
    require_permutation(P)
    if S.shape != P.shape:
        raise ValueError('State and permutation sizes differ')
    S_new = np.empty_like(S)
    S_new[P] = S
    return S_new


R_cycles = [
    (27, 29, 35, 33),
    (28, 32, 34, 30),
    (38, 2, 51, 11),
    (41, 5, 48, 14),
    (44, 8, 45, 17)
]

P_R = permutation_from_cycles(N_STICKERS, R_cycles)

U_cycles = [
    (0, 2, 8, 6),
    (1, 5, 7, 3),
    (36, 18, 45, 27),
    (37, 19, 46, 28),
    (38, 20, 47, 29)
]

P_U = permutation_from_cycles(N_STICKERS, U_cycles)

L_cycles = [
    (18, 20, 26, 24),
    (19, 23, 25, 21),
    (36, 9, 53, 0),
    (39, 12, 50, 3),
    (42, 15, 47, 6)
]

P_L = permutation_from_cycles(N_STICKERS, L_cycles)

D_cycles = [
    (9, 11, 17, 15),
    (10, 14, 16, 12),
    (42, 33, 51, 24),
    (43, 34, 52, 25),
    (44, 35, 53, 26)
]

P_D = permutation_from_cycles(N_STICKERS, D_cycles)

F_cycles = [
    (36, 38, 44, 42),
    (37, 41, 43, 39),
    (6, 27, 11, 26),
    (7, 30, 10, 23),
    (8, 33, 9, 20)
]

P_F = permutation_from_cycles(N_STICKERS, F_cycles)

B_cycles = [
    (45, 47, 53, 51),
    (46, 50, 52, 48),
    (0, 24, 17, 29),
    (1, 21, 16, 32),
    (2, 18, 15, 35)
]

P_B = permutation_from_cycles(N_STICKERS, B_cycles)

MOVES = {
    "R": P_R,
    "L": P_L,
    "U": P_U,
    "D": P_D,
    "F": P_F,
    "B": P_B
}


ALL_MOVES = MOVES.copy()
for name, P in MOVES.items():
    half = P[P]
    ALL_MOVES[name + '2'] = half
    ALL_MOVES[name + "'"] = P[half]


def compose_permutations(P: np.ndarray, Q: np.ndarray) -> np.ndarray:
    '''Return Q after P on the same set of positions.'''
    require_permutation(P)
    require_permutation(Q)
    if P.shape != Q.shape:
        raise ValueError('Permutation sizes differ')
    return Q[P]


def invert_permutation(P: np.ndarray) -> np.ndarray:
    '''Recover each destination's source.'''
    require_permutation(P)
    P_inv = np.empty_like(P)
    P_inv[P] = np.arange(len(P))
    return P_inv


def permutation_power_naive(P: np.ndarray, k: int) -> np.ndarray:
    '''Compute an integer power by repeated composition.'''
    require_permutation(P)
    k = integer(k, 'exponent')
    if k < 0:
        P = invert_permutation(P)
    result = np.arange(len(P))
    for _ in range(abs(k)):
        result = compose_permutations(result, P)
    return result


def permutation_power(P: np.ndarray, k: int) -> np.ndarray:
    '''Compute an integer power by binary exponentiation.'''
    require_permutation(P)
    k = integer(k, 'exponent')
    if k < 0:
        P = invert_permutation(P)
        k = -k

    result = np.arange(len(P))
    base = P.copy()

    while k > 0:

        if k % 2 == 1:
            result = compose_permutations(result, base)

        k = k // 2

        if k > 0:
            base = compose_permutations(base, base)

    return result


def permutations_commute(P: np.ndarray, Q: np.ndarray) -> bool:
    """Test whether reversing execution order leaves the map unchanged."""
    return np.array_equal(
        compose_permutations(P, Q),
        compose_permutations(Q, P)
    )


SequenceInput = str | list[str] | tuple[str, ...]


def parse_sequence(sequence: str) -> list[str]:
    '''Read compact or whitespace-separated face turns.'''
    if not isinstance(sequence, str):
        raise TypeError('Expected text')
    compact = ''.join(sequence.split())
    token = r"[RLUDFB]['2]?"
    if not re.fullmatch(f'(?:{token})*', compact):
        raise ValueError('Invalid move sequence')
    return re.findall(token, compact)


def tokens(sequence: SequenceInput) -> list[str]:
    '''Normalise text or a sequence of individual moves.'''
    if isinstance(sequence, str):
        return parse_sequence(sequence)
    if not isinstance(sequence, (list, tuple)):
        raise TypeError('Expected text, list or tuple')
    for move in sequence:
        if not isinstance(move, str) or move not in ALL_MOVES:
            raise ValueError(f'Invalid move: {move!r}')
    return list(sequence)


def sequence_to_permutation(sequence: SequenceInput) -> np.ndarray:
    '''Compose the moves from left to right.'''
    result = IDENTITY.copy()
    for move in tokens(sequence):
        result = compose_permutations(result, ALL_MOVES[move])
    return result


def invert_move(move: str) -> str:
    '''Reverse a single turn, leaving half-turns unchanged.'''
    if not isinstance(move, str) or move not in ALL_MOVES:
        raise ValueError(f'Invalid move: {move!r}')
    if move.endswith('2'):
        return move
    return move[:-1] if move.endswith("'") else move + "'"


def invert_sequence(sequence: SequenceInput) -> list[str]:
    '''Undo the last move first and continue backwards.'''
    return [invert_move(move) for move in reversed(tokens(sequence))]
