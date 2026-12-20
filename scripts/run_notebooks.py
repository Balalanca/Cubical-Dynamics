"""Execute in fresh Python processes, without overwriting the archived outputs."""

import subprocess
import sys
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]


def execute(number: int) -> dict:
    """Run the notebook's ordinary Python cells and expose results for data export."""
    import matplotlib

    matplotlib.use("Agg")
    file = next((ROOT / "notebooks").glob(f"{number:02}_*.ipynb"))
    book = nbformat.read(file, as_version=4)
    nbformat.validate(book)
    ns = {"__name__": "__main__"}
    for i, cell in enumerate(book.cells):
        if cell.cell_type == "code":
            exec(compile(cell.source, f"{file.name} cell {i}", "exec"), ns)
    return ns


if __name__ == "__main__":
    if len(sys.argv) > 1:
        execute(int(sys.argv[1]))
    else:
        for i in range(1, 10):
            print(f"Running notebook {i:02}", flush=True)
            subprocess.run([sys.executable, __file__, str(i)], check=True, cwd=ROOT)
