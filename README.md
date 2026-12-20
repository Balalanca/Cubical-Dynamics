# Cubical Dynamics

**Computational Group Theory, Stochastic Dynamics and Combinatorial Optimisation**

[Technical report · PDF](report/cubical-dynamics.pdf) · [Notebook roadmap](#notebook-roadmap) · [Data dictionary](docs/data.md) · [Validation](docs/validation.md)

> Given a fixed sequence of legal moves, how many repetitions restore the initial configuration?

Try `R U`. After 35 repetitions every piece is back in its slot. Some orientations are still wrong. After **105 repetitions** every sticker is home, regardless of the legal starting configuration.

The same question leads to three different problems on the fixed-centre 3×3×3 cube group. Count the transformations of each period. Follow the period as a random word grows. Then reverse the problem and find a shortest word for every possible period.

## Principal results

| Question | Result | Evidence |
| --- | --- | --- |
| How many possibilities? | 43,252,003,274,489,856,000 legal configurations, **73 orders** | [Two exact counts](data/order_counts.csv) |
| What is the longest period? | 1,260 for one element. The least common return time for all elements is 55,440. | [Integer enumeration](src/cubical_dynamics/enumeration.py) |
| What is typical under uniform sampling? | Mean 120.75248, median 70, mode 60 (9.7104%). Exactly 1 in 840 has order 1,260. | [Probability law](results/order_laws.csv) |
| Does a longer word have higher expected order? | Excluding consecutive turns of the same face, the mean drops from 96.9431 at four moves to 92.8476 at five. | [Exact word counts](results/short.csv) |
| What persists under random moves? | Quarter-turn walks alternate between parity limits with mean orders 152.3237 and 89.1813. Allowing half-turns gives convergence to uniform configurations. | [Walk experiment](results/walks.csv) |
| Which order is hardest to reach? | **11 takes ten moves** in either metric. Order 1,260 takes five HTM or six QTM moves. | [146 verified witnesses](results/witnesses.csv) |

![Exact probabilities on logarithmic axes and the ten most frequent orders](figures/01-orders.png)

The identity occurs once. Order 60 occurs more than four quintillion times. Sampling the 73 periods uniformly would describe a different experiment.

## From cycles to walks and shortest words

The forward permutation sends each sticker to its destination. Its disjoint cycles must close simultaneously, so their lengths combine by least common multiple. Partitioning eight corners and twelve edges by cycle type reduces the counting problem to small tables of orientation sums, signs and periods. A second calculation counts solutions of power equations. [Mathematical guide](docs/mathematics.md)

**HTM** counts a quarter-turn or a half-turn as one move. **QTM** counts a half-turn as two quarter-turns. Model A samples moves independently. Model B remembers the previous face and excludes it. The experiments use 580,000 words and a separate 40,000 trajectories with nine observations each.

![Empirical order distances and the one-sticker distance compared with full-state lower bounds](figures/03-distances.png)

By move ten, one corner sticker in HTM A is within 0.014 of uniform in total variation. The full configuration is still more than 0.99999 away. The shaded band measures histogram noise for 10,000 draws from the exact order law.

Breadth-first search covers short words. Conjugation and coordinate symmetries reduce deeper layers. A meet-in-the-middle search for order 11 matches corner actions before checking the edges. Replaying a witness verifies attainment. Exhausting shorter layers establishes minimality.

[Mean and spread](figures/02-moments.pdf) · [Parity limits](figures/04-parity.pdf) · [All minimum lengths](figures/05-lengths.pdf) · [Metric comparison](figures/06-gaps.pdf)

## Notebook roadmap

Start with 01 for the derivation or 09 for the synthesis. Open a fresh Colab CPU runtime and run the cells in order. The links pin a reviewed revision. No personal Drive files are needed.

| Notebook | Question | Main result or method | Run |
| --- | --- | --- | --- |
| [01 · Foundations](notebooks/01_mathematical_foundations.ipynb) | Why must a word return? | Finiteness and cancellation | [Open in Colab](https://colab.research.google.com/github/Balalanca/cubical-dynamics/blob/44a5732ce170fdca973211e8487d8a2ea107d5e2/notebooks/01_mathematical_foundations.ipynb) |
| [02 · Representation](notebooks/02_cube_representation.ipynb) | Where does each sticker go? | Forward permutations | [Open in Colab](https://colab.research.google.com/github/Balalanca/cubical-dynamics/blob/44a5732ce170fdca973211e8487d8a2ea107d5e2/notebooks/02_cube_representation.ipynb) |
| [03 · Order calculation](notebooks/03_order_calculation.ipynb) | How many repetitions? | Cycles, LCM and timings | [Open in Colab](https://colab.research.google.com/github/Balalanca/cubical-dynamics/blob/44a5732ce170fdca973211e8487d8a2ea107d5e2/notebooks/03_order_calculation.ipynb) |
| [04 · Group structure](notebooks/04_cube_group_structure.ipynb) | Which states are legal? | Position, orientation and parity | [Open in Colab](https://colab.research.google.com/github/Balalanca/cubical-dynamics/blob/44a5732ce170fdca973211e8487d8a2ea107d5e2/notebooks/04_cube_group_structure.ipynb) |
| [05 · Enumeration](notebooks/05_combinatorial_enumeration.ipynb) | How frequent is each order? | Partitions and fixed powers | [Open in Colab](https://colab.research.google.com/github/Balalanca/cubical-dynamics/blob/44a5732ce170fdca973211e8487d8a2ea107d5e2/notebooks/05_combinatorial_enumeration.ipynb) |
| [06 · Probability](notebooks/06_probability_and_monte_carlo.ipynb) | Does expected order increase? | Exact counterexample and 580,000 trials | [Open in Colab](https://colab.research.google.com/github/Balalanca/cubical-dynamics/blob/44a5732ce170fdca973211e8487d8a2ea107d5e2/notebooks/06_probability_and_monte_carlo.ipynb) |
| [07 · Random walks](notebooks/07_markov_chains_and_random_walks.ipynb) | What converges to uniformity? | Lifted chains and parity limits | [Open in Colab](https://colab.research.google.com/github/Balalanca/cubical-dynamics/blob/44a5732ce170fdca973211e8487d8a2ea107d5e2/notebooks/07_markov_chains_and_random_walks.ipynb) |
| [08 · Optimisation](notebooks/08_combinatorial_optimisation.ipynb) | How short can a witness be? | BFS, symmetry and exhaustive search | [Open in Colab](https://colab.research.google.com/github/Balalanca/cubical-dynamics/blob/44a5732ce170fdca973211e8487d8a2ea107d5e2/notebooks/08_combinatorial_optimisation.ipynb) |
| [09 · Conclusions](notebooks/09_research_conclusions.ipynb) | Which results survive cross-checking? | Synthesis, literature and certificates | [Open in Colab](https://colab.research.google.com/github/Balalanca/cubical-dynamics/blob/44a5732ce170fdca973211e8487d8a2ea107d5e2/notebooks/09_research_conclusions.ipynb) |

## Reproduction

From an activated Python 3.11 or 3.13 environment in the repository root, run the fast checks and exact calculations first.

```sh
python -m pip install -r requirements.txt
python -m pytest -q
python scripts/verify_counts.py
python scripts/reproduce.py exact
```

For the complete numerical experiments, shortest-word catalogue and figures, run the following. They overwrite generated tables and figures. The search includes Numba compilation.

```sh
python scripts/reproduce.py experiment
python scripts/reproduce.py search
python scripts/figures.py
```

See the [reproduction guide](docs/reproduction.md) for Colab, quick examples, full notebook execution, dependencies and report compilation.

## Repository map

[Notebooks](notebooks/) carry the investigation. The [Python package](src/cubical_dynamics/) supplies reusable algorithms. [Scripts](scripts/) regenerate the [source counts](data/), [results](results/) and [figures](figures/). [Tests](tests/) and [CI](.github/workflows/verify.yml) check the archive. [Documentation](docs/) accompanies the [LaTeX source](report/cubical-dynamics.tex) and [report](report/cubical-dynamics.pdf).

## Scope and open questions

Only outer face turns are allowed. Centre orientations are ignored. The catalogue records one minimiser per target and metric. Counting all minimisers and sharpening mixing bounds for the restricted walk remain open within this study.

## Prior work

[Bandelow](https://maths-people.anu.edu.au/~burkej/cube/bandelow.pdf#page=60) describes cycle orders. [OEIS A338883](https://oeis.org/A338883) and [A339122](https://oeis.org/A339122/b339122.txt) agree with all 73 pairs. The archived [Cubic Circular table](https://www.jaapsch.net/puzzles/cubic3.htm) differs in 13 counts despite the same total. The cause is unresolved. [Boland](https://www.math.rwth-aachen.de/~Martin.Schoenert/Cube-Lovers/Michiel_Boland__Order_problems.html) posed the shortest-word question. [Qu, Rokicki and Yang](https://arxiv.org/abs/2410.20630) give a stronger full-state lower bound for independent HTM.

## Author and citation

[Balalanca](https://github.com/Balalanca) · [Citation metadata](CITATION.cff) · [Changelog](CHANGELOG.md)

The [MIT licence](LICENSE) covers original software only, including original notebook code. Prose, figures, datasets and third-party material are excluded from this grant.
