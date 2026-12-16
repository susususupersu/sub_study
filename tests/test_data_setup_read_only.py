from src.config import ROOT


def test_analysis_status_does_not_initialize_or_modify_workspace():
    source = (ROOT / "analysis/00_data_setup.py").read_text(encoding="utf-8")
    assert "workspace_status" in source
    assert "initialize_data_workspace" not in source
    setup = (ROOT / "scripts/setup_data_workspace.py").read_text(encoding="utf-8")
    assert "dataset_register_template.csv" in setup
    assert "expected_count = 137" not in setup
