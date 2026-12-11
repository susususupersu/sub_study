import nbformat
from scripts.run_all import starter_notebooks

def test_notebook_templates():
    paths = starter_notebooks()
    assert len(paths) == 14
    for path in paths:
        book = nbformat.read(path, as_version=4)
        nbformat.validate(book)
        assert book.cells
        assert all(not c.get("outputs", []) for c in book.cells if c.cell_type == "code")
