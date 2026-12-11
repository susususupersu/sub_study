import pytest

from scripts.run_all import resolve_kernel
from scripts.check_environment import find_missing_modules, validate_project_kernel


def test_notebook_runner_requires_an_explicitly_available_kernel():
    assert resolve_kernel("sub_study", {"sub_study": "/tmp/kernel"}) == "sub_study"
    with pytest.raises(SystemExit, match="not installed"):
        resolve_kernel("sub_study", {"python3": "/tmp/python3"})


def test_notebook_runner_error_lists_available_kernels():
    with pytest.raises(SystemExit, match="python3"):
        resolve_kernel("sub_study", {"python3": "/tmp/python3"})


def test_environment_checker_reports_all_missing_modules():
    def importer(name):
        if name in {"streamlit", "plotly"}:
            raise ModuleNotFoundError(name)
        return object()

    assert find_missing_modules(importer) == ["streamlit", "plotly"]


def test_environment_checker_requires_project_kernel():
    assert validate_project_kernel({"sub_study": "/tmp/kernel", "python3": "/tmp/python3"})
    assert not validate_project_kernel({"python3": "/tmp/python3"})


def test_starter_suite_does_not_execute_personal_drafts(tmp_path):
    import shutil
    from src.config import ROOT
    from scripts.run_all import starter_notebooks
    shutil.copytree(ROOT / 'config', tmp_path / 'config')
    for path in starter_notebooks():
        target = tmp_path / path.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(path.read_bytes())
    draft = tmp_path / 'notebooks/members/member_01/unfinished.ipynb'
    draft.write_text('unfinished', encoding='utf-8')
    assert len(starter_notebooks(tmp_path)) == 14
    assert draft not in starter_notebooks(tmp_path)
