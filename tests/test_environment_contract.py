from src.config import ROOT


def test_python_support_and_ci_test_step_are_explicit():
    project = (ROOT / "config/project.yaml").read_text(encoding="utf-8")
    checker = (ROOT / "scripts/check_environment.py").read_text(encoding="utf-8")
    workflow = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
    ci = (ROOT / "scripts/ci_validate.py").read_text(encoding="utf-8")
    tracking = (ROOT / "scripts/bootstrap_tracking.py").read_text(encoding="utf-8")
    project_bootstrap = (ROOT / "scripts/bootstrap_org_project.py").read_text(encoding="utf-8")
    windows_setup = (ROOT / "scripts/setup.bat").read_text(encoding="utf-8")
    linux_setup = (ROOT / "scripts/setup.sh").read_text(encoding="utf-8")
    assert 'python_default: "3.12"' in project
    assert '"3.12", "3.13"' in project
    assert "(3, 12), (3, 13)" in checker
    assert 'python-version: ["3.12", "3.13"]' in workflow
    assert "(3,12),(3,13)" in windows_setup
    assert "uv python find 3.12" in windows_setup
    assert "uv python find 3.13" in windows_setup
    assert '.reconfigure(encoding="utf-8")' in tracking
    assert '.reconfigure(encoding="utf-8")' in project_bootstrap
    assert "(3, 12), (3, 13)" in linux_setup
    assert 'run("-m", "ruff", "check", "src", "scripts", "dashboard", "analysis", "tests")' in ci
    assert 'run("-m", "pytest", "-q")' in ci
