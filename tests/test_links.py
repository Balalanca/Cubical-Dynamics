"""Resolve repository document links and check Colab paths without network access."""

import re
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]


def test_document_links():
    books = sorted((ROOT / "notebooks").glob("*.ipynb"))
    assert len(books) == 9
    for p in [*ROOT.glob("*.md"), *ROOT.glob("docs/*.md"), *books]:
        if p.suffix == ".ipynb":
            content = "\n".join(
                c.source for c in nbformat.read(p, 4).cells if c.cell_type == "markdown"
            )
        else:
            content = p.read_text(encoding="utf8")
        for url in re.findall(r"\]\(([^)]+)\)", content):
            if url.startswith(("https://", "#")):
                continue
            path = (p.parent / url.split("#")[0]).resolve()
            assert path.is_relative_to(ROOT) and path.exists(), (p, url)
    readme = (ROOT / "README.md").read_text(encoding="utf8")
    targets = re.findall(
        r"https://colab\.research\.google\.com/github/Balalanca/cubical-dynamics/blob/[a-f0-9]{40}/(notebooks/[^)]+)",
        readme,
    )
    assert targets == [p.relative_to(ROOT).as_posix() for p in books]
