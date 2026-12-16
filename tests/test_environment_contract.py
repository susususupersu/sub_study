from src.config import ROOT


def test_single_python_version_and_small_ci():
    project = (ROOT / "config/project.yaml").read_text(encoding="utf-8")
    version_file = (ROOT / ".python-version").read_text(encoding="utf-8").strip()
    checker = (ROOT / "scripts/check_environment.py").read_text(encoding="utf-8")
    workflow = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
    windows_setup = (ROOT / "scripts/setup.bat").read_text(encoding="utf-8")
    linux_setup = (ROOT / "scripts/setup.sh").read_text(encoding="utf-8")

    assert version_file == "3.13.8"
    assert 'python_default: "3.13.8"' in project
    assert 'python_supported: ["3.13.8"]' in project
    assert "SUPPORTED_PYTHON = (3, 13, 8)" in checker
    assert 'python-version: "3.13.8"' in workflow
    assert "matrix:" not in workflow
    assert "ubuntu-latest" not in workflow
    assert "3.13.8" in windows_setup
    assert "3.13.8" in linux_setup
