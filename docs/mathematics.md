# Notation and algorithm guide

## From a word to a period

A configuration records where each solved sticker has moved. A transformation acts on those destinations. Both use the same group after choosing solved as the origin. The group order counts configurations. The element order counts repetitions.

In [cube.py](../src/cubical_dynamics/cube.py), face blocks are U D L R F B, each row-major as viewed from outside. The entry at source index i is its destination. If p is followed by q, use `q[p]`. To read which sticker occupies each slot, invert with `np.argsort(p)` before passing to [cubies.py](../src/cubical_dynamics/cubies.py). A cubie is one physical piece. Its position and orientation are separate coordinates. Common permutation sign constrains positions. The two modular sums constrain orientations.

[orders.py](../src/cubical_dynamics/orders.py) visits each sticker once after parsing. A length-j cycle of pieces with accumulated shift r modulo m closes after $j m / \gcd(m,r)$ moves of the whole transformation. The permutation period is the LCM of the contributions. For RU the positional period is 35 and the sticker period is 105.

## Counting without listing configurations

[enumeration.py](../src/cubical_dynamics/enumeration.py) groups labelled permutations by partitions. For each cycle, all but one orientation can be chosen freely for a prescribed sum. A dynamic program retains the running residue and LCM, filtering for residue zero at the end. Matching signs are combined. [Fixed powers](../scripts/verify_counts.py) instead counts solutions to the t-th power equation, then subtracts the exact counts of proper divisors. Their common support exhausts the known group cardinality. The largest value and the LCM of this support answer different questions.

## Sampling and convergence

[probability.py](../src/cubical_dynamics/probability.py) distinguishes independent moves from the different-face model. The latter excludes even a repeated quarter-turn on the same face. This restriction belongs to the sampling model. Imposing it during QTM optimisation could remove shortest solutions.

[walks.py](../src/cubical_dynamics/walks.py) augments the state with the last face for B. TV is half the sum of absolute differences. Uniform stationarity is compatible with period two. From solved, QTM alternates common permutation sign. A many-to-one observation can only decrease TV, so rapid convergence of sticker position or element order supplies no upper bound for mixing on configurations.

## What certifies a minimum?

[optimisation.py](../src/cubical_dynamics/optimisation.py) supplies small-layer BFS and witness checks. The full proof lives in [08](../notebooks/08_combinatorial_optimisation.ipynb) and the [09 appendix](../notebooks/09_research_conclusions.ipynb). BFS covers depth four. Reduced depth-first search uses cyclic conjugation and coordinate symmetries, testing its compiled implementation against the reference generator. One-axis words have order dividing four and are resolved early. Beam and random hits give upper bounds only.

Order 110 first appears at depths seven and eight. For 11 all corner stickers must be fixed. Splitting a word into one half followed by the inverse of another reduces the test to matching corner signatures. All collisions are retained. Exhaustion of HTM lengths eight and nine closes the lower bound for both metrics. A length-ten QTM witness supplies both upper bounds. See the [report](../report/cubical-dynamics.pdf) for proofs, complexity and candidate totals.
