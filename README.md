# Periodic Dynamics of the Rubik’s Cube

How many times must you repeat a fixed move sequence to restore a 3×3×3 cube? The answer is the **order** of its sticker permutation, the least common multiple of its cycle lengths. For example, repeating `R U` restores the pieces to their original positions after 35 repetitions. Restoring their orientations takes 105 repetitions, or 210 individual turns.

[**Start with the research report**](10_research_conclusions.ipynb) for the proofs, experiments, literature comparison and executable search appendix. The project studies a fixed-centre cube with outer face turns only. Centre orientation is ignored.

## Results

The group contains **43,252,003,274,489,856,000 transformations** with **73 possible orders**. Under uniform sampling of transformations, the mean order is 120.7525 and the median is 70. The most common order is 60, attained by 4,199,961,633,799,421,952 transformations. Exactly 51,490,480,088,678,400 transformations have order 1,260, the maximum. That is one in 840.

The [exact counts](order_counts.csv) count each transformation once. Different move sequences can produce the same transformation, so uniformly sampled words can give a different distribution. Use arbitrary-precision integers when reading the counts.

### How short can a sequence be?

The half-turn metric (HTM) counts a 180° face turn as one move. The quarter-turn metric (QTM) counts it as two. A prime reverses a turn. A suffix 2 denotes a half-turn.

| Target order | HTM minimum | QTM minimum | One shortest HTM sequence |
| ---: | ---: | ---: | --- |
| 2 | 1 | 2 | `R2` |
| 11 | 10 | 10 | `R F D B L R' D' R' U' L'` |
| 105 | 2 | 2 | `R U` |
| 1,260 | 5 | 6 | `R U' R B' L2` |

Order 11 is the only target requiring ten moves in both metrics. [Notebook 08](08_combinatorial_optimisation.ipynb) gives a shortest sequence for every order in each metric and verifies all 146 examples by direct repetition.

### What changes in a random walk?

Starting from solved, each quarter-turn flips corner permutation parity. With quarter-turns alone, the limiting mean order is 152.32 at even lengths and 89.18 at odd lengths. Allowing half-turns gives convergence to the uniform order law under both sampling rules studied. Agreement of order histograms alone cannot establish that the full cube has mixed.

## Reading order

| Notebook | Question |
| --- | --- |
| [01 · Mathematical foundations](01_mathematical_foundations.ipynb) | Why must a fixed sequence return? |
| [02 · Cube representation](02_cube_representation.ipynb) | How do face turns permute the 54 stickers? |
| [03 · Order calculation](03_order_calculation.ipynb) | How can we compute the first return without repeating the sequence? |
| [04 · Cube group structure](04_cube_group_structure.ipynb) | Which piece permutations and orientations are reachable? |
| [05 · Combinatorial enumeration](05_combinatorial_enumeration.ipynb) | How many transformations have each order? |
| [06 · Probability and Monte Carlo](06_probability_and_monte_carlo.ipynb) | How does the sampling rule affect observed orders? |
| [07 · Markov chains and random walks](07_markov_chains_and_random_walks.ipynb) | Which walks converge, and which alternate between two limits? |
| [08 · Combinatorial optimisation](08_combinatorial_optimisation.ipynb) | What is the shortest sequence attaining each order? |
| [10 · Research conclusions](10_research_conclusions.ipynb) | Which results are proved, computed or empirical, and how do they compare with prior work? |

The numbering skips 09 because larger cubes are outside the scope of this study.

## Reproduction

- **Report.** Open Notebook 10 in Google Colab with a Python 3 runtime, NumPy and Numba. Choose **Runtime → Run all**. The report includes the six face maps and needs no external data, Drive mount or previous notebook state.
- **Individual notebooks.** For 03, 04, 06, 07 and 08, upload [cube.py](cube.py) to the Colab session before running the cells, or use the Drive setup in the notebook. The module comes from Notebook 02. Notebook 05 uses only the Python standard library. The simulations use NumPy and Matplotlib, and the compiled search in 08 uses Numba.
- **Independent frequency check.** Run `python verify_counts.py` with Python 3.10 or later. The [script](verify_counts.py) checks exponents 1 through 1,260 using the upper bound proved in Notebook 05 and rewrites `order_counts.csv`. It needs no notebook state.
