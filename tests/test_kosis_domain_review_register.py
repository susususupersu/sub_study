import pytest
from scripts.build_kosis_domain_review_register import main


def test_retired_register_entrypoint_explains_current_workflow():
    with pytest.raises(SystemExit, match="과거 전체 표 메타데이터 검토 대장은 종료"):
        main()
