from src.config import ROOT

def test_data_setup_script_is_read_only():
    source = (ROOT / "analysis/00_data_setup.py").read_text(encoding="utf-8")
    assert "workspace_status" in source
    assert "initialize_data_workspace" not in source
    assert "refresh_acquisition_register" not in source
