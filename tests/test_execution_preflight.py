from scripts.check_environment import find_missing_modules, REQUIRED_MODULES
from scripts.run_all import starter_scripts
from scripts.setup_data_workspace import _ensure_console_encoding
from src.config import ROOT
import shutil


def test_environment_checker_reports_missing_modules():
    def importer(name):
        if name in {"streamlit", "plotly"}:
            raise ModuleNotFoundError(name)
        return object()

    assert find_missing_modules(importer) == ["streamlit", "plotly"]


def test_no_ai_or_notebook_dependency():
    assert not {"ipykernel", "nbformat", "nbclient", "ollama", "openai"} & set(REQUIRED_MODULES)
    requirements = (ROOT / "requirements.txt").read_text().lower()
    assert not any(
        x in requirements
        for x in ("ipykernel", "nbformat", "nbclient", "nbconvert", "ollama", "openai")
    )


def test_korean_console_output_uses_utf8_when_required():
    class FakeConsole:
        encoding = "cp1252"

        def reconfigure(self, encoding):
            self.encoding = encoding

    console = FakeConsole()
    _ensure_console_encoding(console)
    assert console.encoding == "utf-8"


def test_starter_suite_does_not_execute_personal_drafts(tmp_path):
    shutil.copytree(ROOT / "config", tmp_path / "config")
    for path in starter_scripts():
        target = tmp_path / path.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(path.read_bytes())

    draft = tmp_path / "analysis/members/member_01/unfinished.py"
    draft.parent.mkdir(parents=True, exist_ok=True)
    draft.write_text("raise RuntimeError()", encoding="utf-8")
    paths = starter_scripts(tmp_path)
    assert len(paths) == 9
    assert draft not in paths
    assert all("members" not in path.parts for path in paths)
