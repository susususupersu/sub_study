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
대시보드: 저장소 루트에서 `streamlit run dashboard/app.py` 실행. `dashboard/app.py`는 KOSIS 통계표 목록·분야 배정·분석 승인·병합 검수 현황을 보여주는 통합 홈이며, `dashboard/pages/1_structure.py`~`5_market.py`는 분야별 독립 분석 페이지다. 분야별 페이지에서 합성 데이터 UI 실습 및 검수된 로컬 PostgreSQL 조회를 선택할 수 있다. 합성 데이터는 화면 기능 실습용이며 실제 통계로 해석하지 않는다. 통합 홈은 실제 통계표가 `approved_for_analysis`로 검수되기 전까지 분석 KPI를 표시하지 않는다.

## 검수 후보의 로컬 PostgreSQL 적재
`scripts/import_candidate.py --csv <후보.csv> --evidence <후보.json> --table-id <표_ID> --table-name <표명> --source-url <공식_URL> --reviewed-local-only`
가상환경에서 실행. 동료가 매핑, 모집단, 원본 해시, CSV와 수치, 단위 및 분류를 확인한 뒤에만 실행한다. SQL Schema를 로컬 DB에 먼저 설치. 실제 표 ID는 기관코드:통계표ID를 canonical ID로 사용(원본 표 ID와 기관코드는 catalog에 별도 보존). 동일 관측은 중복 적재하지 않고 값이 다르면 실패 및 트랜잭션 롤백한다. 변경된 통계 확정본은 별도 버전/마이그레이션 설계 후 적용한다. 공동 DB 접속이나 적재는 미구현·별도 승인.

## 연도 가로형·복합 헤더 실습
`python scripts/prepare_data.py --input tests/fixtures/synthetic_wide.csv --mapping tests/fixtures/synthetic_wide_mapping.yaml --output-name synthetic_wide_demo_v1.csv`
헤더 행 수, 식별 컬럼, 각 연도 컬럼을 직접 명시한다. 공란/중복 헤더, 누락된 매핑, 열 수 불일치, 중복 연도는 실패 처리. 실제 KOSIS 복합 통계표의 병합셀·복수 지표·분류 조합은 원자료 확인 후 별도 어댑터를 추가한다.
## 검수된 로컬 통계 조회
원문·정의·이용조건·수치·매핑·적재를 확인한 후 catalog의 dataset_id(기관코드:표ID), domain, population, unit, 공식 URL을 기록하고 담당자와 동료가 PR에서 검수한다. 검수 후 status를 approved_for_analysis로 설정한다. 이는 팀 운영상 승인 기록이며 DB 자체 인증을 대체하지 않는다. Streamlit에서 검수된 로컬 PostgreSQL 통계표 조회 선택 → 표 → 동일 계열 → 연도 필터. DB는 로컬 개발용만, 조회 트랜잭션은 읽기 전용. 합성 데이터는 별도 UI. 실제 KOSIS 값과 비교하기 전 분석 완료로 처리하지 않는다.
