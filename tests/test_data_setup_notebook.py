import nbformat

from src.config import ROOT


def test_data_setup_notebook_is_valid_and_has_no_saved_outputs():
    path = ROOT / "notebooks/00_data_setup.ipynb"
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    assert notebook.cells
    assert all(not cell.get("outputs", []) for cell in notebook.cells if cell.cell_type == "code")
    source = "\n".join("".join(cell.get("source", [])) for cell in notebook.cells)
    assert "workspace_status" in source
    assert "inspect_source" in source
    assert "실제 KOSIS 통계값을 생성하거나 자동 다운로드하지 않습니다" in source
