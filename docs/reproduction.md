# Reproducing Cubical Dynamics

## Google Colab

Use the [roadmap](../README.md) to open an immutable snapshot. Select a standard Python CPU runtime and run cells in order. Notebook 01 is a reading chapter. The remaining notebooks work independently. Save a copy if you want to keep edits. No access to the author's Drive is required.

Notebooks 03, 04, 06, 07 and 08 install the shared package from [this revision](https://github.com/Balalanca/cubical-dynamics/tree/33281c74a5970b7d9ad8f5dd90e293d09529eea2) when missing. A fresh runtime avoids a previously installed package taking precedence. The setup relies on Colab's standard NumPy, Matplotlib and Numba. If an import is missing, use a separate code cell with `%pip install numpy matplotlib numba`, restart the session and rerun. Installation needs internet access. Ordinary computation uses no online datasets.

For a **quick demonstration**, run 02 and the cycle examples of 03. For **standard reproduction**, run through 05 for the exact results, then 06 and 07 for experiments. For **full reproduction**, include 08 and 09. The latter repeats substantial computations so it can stand alone. Allow for Numba compilation and exponential search. If a runtime ends, the archived notebooks and tables remain readable. A partial run supplies no new minimality certificate.

## Local Python

Use a fresh virtual environment in the repository root. The tested research environment was Python 3.13 with NumPy 2.4.2, Matplotlib 3.10.8 and Numba 0.65.1. CI exercises the lightweight checks on 3.11 and 3.13. Dependencies are ranges in [pyproject.toml](../pyproject.toml). The requirements file installs the package in editable mode with research extras. Record resolved versions for precise comparisons. Git is required for cloning.

```sh
git clone --branch v1.0.0 https://github.com/Balalanca/cubical-dynamics.git
cd cubical-dynamics
python -m venv .venv
```

Activate with `source .venv/bin/activate` in bash or `.\.venv\Scripts\Activate.ps1` in PowerShell. Omit the branch option for the latest development version.

```sh
python -m pip install -r requirements.txt
python -m pytest -q
python -c "from cubical_dynamics.orders import sequence_order; print(sequence_order('R U'))"
```

The example prints 105. Use normal Python with assertions enabled. Run the following in a clean checkout because table and figure commands overwrite their respective generated files.

| Goal | Command | Expected result |
| --- | --- | --- |
| Verify the stored law independently | `python scripts/verify_counts.py` | All 73 integer counts agree |
| Recompute both exact methods | `python scripts/reproduce.py exact` | Joint law, counts and moments |
| Repeat the two experiments | `python scripts/reproduce.py experiment` | Five tables from 06–07, including exact short words |
| Rebuild the catalogue | `python scripts/reproduce.py search` | All shortest witnesses and printed layer checks from 08 |
| Run all three export stages | `python scripts/reproduce.py all` | Same outputs as the preceding three commands |
| Extract timing ratios from saved outputs | `python scripts/benchmarks.py` | Four archived comparisons |
| Regenerate figures | `python scripts/figures.py` | Six PNG and six vector PDF files |
| Run one investigation | `python scripts/run_notebooks.py 3` | Includes live benchmark measurements |
| Check all notebooks | `python scripts/run_notebooks.py` | Fresh Python process per notebook, archived outputs untouched |

The runner validates notebook format and executes ordinary Python cells with a noninteractive plotting backend. Warnings about showing a noninteractive canvas are expected. Open a notebook in Colab for interactive display. A successful export never uses saved output as a substitute for computation. The separate benchmark extractor intentionally reads the archived timings.

After a full run, repeat pytest and inspect `git diff -- data results`. Exact tables should match. Investigate any differences in RNG implementation or rounding before accepting changed empirical results. Hardware timings and figure bytes can vary. CI on pushes and pull requests verifies exact regeneration and fast tests. The optional full job uses the manual workflow input `full` in [GitHub Actions](https://github.com/Balalanca/cubical-dynamics/actions/workflows/verify.yml).

## Report

Install Tectonic separately. From the repository root, with the PDF figures present, run `tectonic report/cubical-dynamics.tex`. The first build can fetch TeX resources. The compiled [report](../report/cubical-dynamics.pdf) is included for readers without TeX.
