# Periodic Dynamics of the Rubik’s Cube

How many times must a move sequence be repeated before a fixed-centre 3×3×3 cube returns to its starting state?

The five notebooks build a labelled sticker model, derive the order of a transformation from its cubie cycles and count all legal transformations by order. The unit of time is one repetition of the entire sequence. For example, repeating RU restores all piece positions after 35 repetitions and all orientations after 105.

## Results

- The group contains 43,252,003,274,489,856,000 elements and 73 distinct orders.
- The largest order is 1,260. Exactly 51,490,480,088,678,400 elements attain it.
- The most common order is 60, with 4,199,961,633,799,421,952 elements.

[Exact counts by order](order_counts.csv) count group elements. Different words can describe the same element. Use arbitrary-precision integers when reading the counts.

## Reading order

1. [Mathematical foundations](01_mathematical_foundations.ipynb) introduces permutations, group actions and periodicity.
2. [Cube representation](02_cube_representation.ipynb) constructs the face turns and defines the forward sticker convention used by [cube.py](cube.py).
3. [Order calculation](03_order_calculation.ipynb) compares ways to calculate first returns.
4. [Cube group structure](04_cube_group_structure.ipynb) proves the reachability conditions and explains how orientations affect each cycle.
5. [Combinatorial enumeration](05_combinatorial_enumeration.ipynb) derives the complete set of orders, proves the maximum and counts the elements at each order.

## Running the project

Open a notebook in Google Colab with a Python 3 runtime. For notebooks 03 and 04, upload cube.py to the session working directory before running all cells. The alternative Drive setup expects the module in My Drive → Colab Notebooks. Notebook 05 needs only the Python standard library.

Run python verify_counts.py with Python 3.10 or later to reproduce the CSV using the power equation from Step 5.7. This calculation uses the upper bound proved in Step 5.6. It checks every integer from 1 to 1,260 and uses no notebook state.
