from streamlit.testing.v1 import AppTest
from src.common.paths import ROOT

def test_pages_start():
    paths = [ROOT / "dashboard/app.py", *sorted((ROOT / "dashboard/pages").glob("*.py"))]
    assert len(paths) == 6
    for path in paths:
        app = AppTest.from_file(str(path)).run(timeout=20)
        assert not app.exception
        assert app.info
        app.checkbox[0].check().run(timeout=20)
        assert not app.exception
        assert app.warning
        app.multiselect[0].set_value([]).run(timeout=20)
        assert not app.exception
        assert any("선택된 데이터" in x.value for x in app.info)

def test_unapproved_local_view():
    app = AppTest.from_file(str(ROOT / "dashboard/app.py")).run(timeout=20)
    app.checkbox[1].check().run(timeout=20)
    assert not app.exception
    assert any("검수 완료 통계표가 없습니다" in x.value for x in app.info)
