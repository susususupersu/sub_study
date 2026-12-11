import pytest
from src.config import ROOT
from dashboard.components.overview import load_catalog


def get_app_test():
    pytest.importorskip("streamlit")
    from streamlit.testing.v1 import AppTest
    return AppTest


def test_overview_search_and_status():
    AppTest = get_app_test()
    catalog = load_catalog()
    app = AppTest.from_file(str(ROOT / "dashboard/app.py")).run(timeout=20)
    assert not app.exception
    assert any(str(len(catalog)) in str(metric.value) for metric in app.metric)
    assert any("KOSIS 137개 통계표 데이터 셋업" in item.value for item in app.subheader)
    assert any("수집 대상 후보" in str(metric.label) for metric in app.metric)
    currentness_caption = next(
        (item.value for item in app.caption if "최신성 검수 상태" in item.value),
        "",
    )
    assert "대기 137" in currentness_caption
    assert "확인 0" in currentness_caption

    if not catalog.empty:
        sample_id = str(catalog.iloc[0]["table_id"])
        app.text_input(key="catalog_search").set_value(sample_id).run(timeout=20)
        assert not app.exception
        assert any("검색 결과" in caption.value for caption in app.caption)

    app.text_input(key="catalog_search").set_value("NONEXISTENT-TEST-ID").run(timeout=20)
    assert not app.exception
    assert any("검색 결과 0개" in caption.value for caption in app.caption)
