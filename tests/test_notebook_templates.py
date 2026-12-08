import nbformat
from src.common.paths import ROOT

def test_notebook_templates():
    paths = [p for p in (ROOT / "notebooks").rglob("*.ipynb") if ".ipynb_checkpoints" not in p.parts]
    assert len(paths) >= 8
    for path in paths:
        book = nbformat.read(path, as_version=4)
        nbformat.validate(book)
        assert book.cells
        assert all(not c.get("outputs", []) for c in book.cells if c.cell_type == "code")
