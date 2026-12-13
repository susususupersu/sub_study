import pytest
from src.config import ROOT


def get_app_test():
    pytest.importorskip("streamlit")
    from streamlit.testing.v1 import AppTest
    return AppTest


def test_pages_start_and_block_unapproved_data(monkeypatch):
    AppTest = get_app_test()
    import pandas as pd
    monkeypatch.setattr("src.repository.approved_catalog", lambda *a, **k: pd.DataFrame())
    paths = [ROOT / "dashboard/app.py", *sorted((ROOT / "dashboard/pages").glob("*.py"))]
    assert len(paths) == 7
    for path in paths:
        app = AppTest.from_file(str(path)).run(timeout=20)
        assert not app.exception
        assert app.info
        assert len(app.checkbox) == 1
        app.checkbox[0].check().run(timeout=20)
        assert not app.exception
        assert any("검수 완료 통계표가 없습니다" in item.value for item in app.info)


def test_unapproved_local_view(monkeypatch):
    AppTest = get_app_test()
    import pandas as pd
    monkeypatch.setattr("src.repository.approved_catalog", lambda *a, **k: pd.DataFrame())
    app = AppTest.from_file(str(ROOT / "dashboard/app.py")).run(timeout=20)
    assert len(app.checkbox) == 1
    app.checkbox[0].check().run(timeout=20)
    assert not app.exception
    assert any("검수 완료 통계표가 없습니다" in item.value for item in app.info)
