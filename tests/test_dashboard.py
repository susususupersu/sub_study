import pytest
from src.config import ROOT


def test_dashboard_home_and_job_pages_start():
    pytest.importorskip("streamlit")
    from streamlit.testing.v1 import AppTest

    paths = [ROOT / "dashboard/app.py", *sorted((ROOT / "dashboard/pages").glob("*.py"))]
    assert len(paths) == 7
    for path in paths:
        app = AppTest.from_file(str(path)).run(timeout=20)
        assert not app.exception


def test_dashboard_home_shows_six_member_structure():
    pytest.importorskip("streamlit")
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(str(ROOT / "dashboard/app.py")).run(timeout=20)
    assert not app.exception
    assert any("6인 회사 직무 체계" in item.label for item in app.expander)
