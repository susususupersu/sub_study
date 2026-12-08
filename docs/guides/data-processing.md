# 공통 전처리 실습 — 합성 fixture
실제 KOSIS 자료는 아직 미확보. 다중 헤더/가로형/다중 분류는 각 표의 메타데이터 검수 후 별도 adapter로 변환한다. 아래 코드는 평탄한 CSV에 대한 공통 규격 실습이며 KOSIS 전체 표 자동 전처리가 아니다.

저장소 루트, .venv 환경:
```bash
python scripts/prepare_data.py --input tests/fixtures/synthetic_flat.csv --mapping tests/fixtures/synthetic_mapping.yaml --output-name synthetic_demo_v1.csv
python -m pytest
```
생성물 data/interim/synthetic_demo_v1.csv 및 JSON 증빙은 Git 제외. 원본 및 기존 결과를 덮어쓰지 않는다. 재실행은 새 output-name.
실제 적용 전 mapping은 통계표 원문·주석·분류 버전·단위·집계 수준에 근거해서 작성, 동료 검수. 0은 수치, '-' 등은 원문에 근거한 결측 사유로 명시. 모르는 기호는 실패하도록 구현. value는 Decimal 처리. 원본 해시와 매핑 해시를 기록.
분야별 표준 관측값은 combine_observations로 세로 결합할 수 있으나 서로 다른 모집단/분류/분모를 동일 지표로 합산하지 않는다. 교차 분석은 merge_registry 및 checked_merge로 별도 검수.
대시보드: streamlit run dashboard/app.py. 기본은 미연결 표시, 선택 시 합성 데이터로 필터/그래프/빈 화면 확인. 실제 지표는 검수된 결과가 확보되면 별도 연결.
