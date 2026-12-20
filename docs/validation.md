# Validation and release review

## Evidence and scope

The starting revision was `3b759b8`. Its nine notebooks, saved output, diagrams, Python implementation, counts, independent verification, README and history were reviewed. The original layout mixed root files with personal runtime setup and skipped a notebook number. A move-only commit preserves the original files before the portability edits. The concluding chapter is now 09. The scope ends with the fixed-centre 3×3×3 cube.

| Evidence | Status and interpretation |
| --- | --- |
| Established results | Return by cancellation, cycle orders, legal configurations, group size, support and maximum are reproduced. The [literature comparison](../notebooks/09_research_conclusions.ipynb) distinguishes the two historical frequency sources. No priority claim is made. |
| Deductions | The exponent is the LCM of the independently checked support. The Markov proofs use persistent last-face memory for Model B and the two-step kernel on each QTM parity class. |
| Exhaustive calculations | Partition and fixed-power counts agree. Exact restricted words give the four-to-five drop. The layer searches establish minima. Direct replay checks attainment separately. |
| Estimates | Independent word batches and path checkpoints are separate experiments. Distances of observed orders and stickers give no certificate of full-state mixing. |
| Unresolved | The cause of the 13 archived frequency differences, counts of all shortest representatives and sharper restricted-walk bounds remain unresolved here. |

## Validation checklist

- [x] Nine numbered notebooks with preserved educational content and saved figures. All nine completed in the Python runner and again in fresh Jupyter kernels, including the exhaustive search in 08 and its reconstruction in 09. Chapter 01 is narrative.
- [x] Valid notebook schemas and code syntax, no saved error outputs. Personal Drive mounting removed. Public package installation tested in an isolated target with RU returning 105.
- [x] Forward permutation and inverse occupancy conventions tested. Sticker and piece orders agree on examples. Illegal flips, twists, permutation signs and damaged pieces are rejected.
- [x] 22 corner and 77 edge partitions. Two independent computations reproduce all 73 archived frequencies, totalling 43,252,003,274,489,856,000. Each parity class has half the total. The maximum is 1,260 and the exponent 55,440.
- [x] Exact rational normalisation, mean, variance and short-word difference. All 58 batches and 36 checkpoint rows regenerated. No replay doubles the sample size.
- [x] Full search rerun. Order 11 exhausted 33,028 and 204,544 HTM matches at depths eight and nine. The ten-turn QTM witness works in both alphabets. Replay checks all 146 words. Fast BFS independently compares the catalogue through depth three.
- [x] All six figure pairs regenerated from the exported tables and visually checked. The report compiled to nine pages. Page layout, table values and citations were reviewed alongside the notebooks.
- [x] All 45 tests and exact verification passed locally and in [hosted checks on Python 3.11 and 3.13](https://github.com/Balalanca/cubical-dynamics/actions/runs/50689722670). The manual hosted reproduction job was skipped by design. Full computations ran locally.
- [x] Reviewed repository paths, internal links, stale numbering and likely credential patterns. A pattern scan cannot guarantee absence of every possible secret.

## Limits on verification

The GitHub README rendered both embedded figures and all nine roadmap rows. Each link opened the expected notebook in Colab. The pinned source files matched the local notebooks. A fresh Google-hosted runtime for every notebook was not tested. Runtime images can change. Recorded benchmark ratios belong to the saved run. The report build may require network access to Tectonic resources and emitted a local Fontconfig configuration warning. The generated pages were inspected. The historical archive links are external and may be intermittent. The September 1995 Boland archive was retrieved directly and both example words were checked computationally.

## Proposed v1.0.0

Review the [changes](../CHANGELOG.md) and [code-only licence](../LICENSE) on the dedicated branch before merging. After approval, verify the default-branch links and manual workflow, update development version metadata and tag the reviewed commit. No release or merge is part of this review.

**Live GitHub description**

Computational group theory, stochastic dynamics and combinatorial optimisation on the 3×3×3 cube group. Exact order laws, random walks and certified shortest words.

**Suggested topics**

computational-mathematics, group-theory, permutation-groups, combinatorics, markov-chains, random-walks, monte-carlo, combinatorial-optimisation, scientific-computing, rubiks-cube, python.
