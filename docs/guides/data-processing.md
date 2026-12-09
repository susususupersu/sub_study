# 공통 전처리 실습 — 합성 fixture
실제 KOSIS 자료는 아직 미확보. 다중 헤더/가로형/다중 분류는 각 표의 메타데이터 검수 후 별도 adapter로 변환한다. 아래 코드는 평탄한 CSV에 대한 공통 규격 실습이며 KOSIS 전체 표 자동 전처리가 아니다.

저장소 루트, .venv 환경:
```bash
python scripts/prepare_data.py --input tests/fixtures/synthetic_flat.csv --mapping tests/fixtures/synthetic_mapping.yaml --output-name synthetic_demo_v1.csv
python -m pytest
```
생성물 data/interim/synthetic_demo_v1.csv 및 JSON 증빙은 Git 제외. 원본 및 기존 결과를 덮어쓰지 않는다. 재실행은 새 output-name.
실제 원본과 매핑 파일은 프로젝트 루트 아래에 보존해야 한다(권장: `data/raw/`, `data/metadata/mappings/`). 외부 경로 파일은 재현 가능한 해시 검증을 위해 후보 생성 단계에서 거부한다. JSON 증빙에는 원본·매핑·출력 SHA256, 경로, 행 수, canonical dataset ID를 기록한다.
실제 적용 전 mapping은 통계표 원문·주석·분류 버전·단위·집계 수준에 근거해서 작성, 동료 검수. 0은 수치, '-' 등은 원문에 근거한 결측 사유로 명시. 모르는 기호는 실패하도록 구현. value는 Decimal 처리. 원본 해시와 매핑 해시를 기록.

분야별 표준 관측값은 combine_observations로 세로 결합할 수 있으나 서로 다른 모집단/분류/분모를 동일 지표로 합산하지 않는다. 교차 분석은 merge_registry 및 checked_merge로 별도 검수.
대시보드: streamlit run dashboard/app.py. 기본은 미연결 표시, 선택 시 합성 데이터로 필터/그래프/빈 화면 확인. 실제 지표는 검수된 결과가 확보되면 별도 연결.

## 전체 카탈로그 읽기 전용 검수
저장소 루트에서 다음 명령을 실행한다.
```bash
python scripts/audit_catalog.py
python scripts/audit_catalog.py --strict
```
첫 명령은 필수 메타데이터 공란, 분야/이용조건 상태, canonical ID, KOSIS 원문 URL, 연도 범위 및 분석 승인 가능 건수를 JSON으로 출력한다. `--strict`는 중복 ID·원문 식별 불일치·잘못된 연도·승인 상태 오류가 있을 때 종료 코드 1을 반환한다. 이 도구는 catalog를 수정하지 않으며, 미검수 항목을 자동 승인하거나 자동 배정하지 않는다.

## 검수 후보의 로컬 PostgreSQL 적재
```bash
python scripts/import_candidate.py --csv data/interim/<candidate>.csv --evidence data/interim/<candidate>.json --table-id <기관코드:통계표ID> --table-name "<catalog의 정확한 표명>" --source-url "<catalog의 공식 URL>" --reviewed-local-only
```
가상환경에서 실행. 동료가 매핑, 모집단, 원본 해시, CSV와 수치, 단위 및 분류를 확인한 뒤에만 실행한다. SQL Schema를 로컬 DB에 먼저 설치.
- `--reviewed-local-only`는 운영자 확인 표시일 뿐, 단독 승인 근거가 아니다.
- 적재 함수가 catalog.csv에서 `status=approved_for_analysis`와 `usage_rights=analysis_allowed` 또는 `redistribution_allowed`를 다시 검증한다.
- dataset ID는 기관코드:통계표ID canonical ID를 사용한다. 표명·공식 URL이 catalog와 다르면 적재를 거부한다.
- 후보 JSON 증빙은 원본 CSV, 매핑 YAML, 변환 결과의 SHA256 및 행 수를 확인한다.
- 합성 `TEST_ONLY` 우회는 CI 전용 함수 인자이며 사용자 CLI에는 노출하지 않는다.
동일 관측은 중복 적재하지 않고 값이 다르면 실패 및 트랜잭션 롤백한다. 변경된 통계 확정본은 별도 버전/마이그레이션 설계 후 적용한다. 공동 DB 접속이나 적재는 미구현·별도 승인.

## 연도 가로형·복합 헤더 실습
`python scripts/prepare_data.py --input tests/fixtures/synthetic_wide.csv --mapping tests/fixtures/synthetic_wide_mapping.yaml --output-name synthetic_wide_demo_v1.csv`
헤더 행 수, 식별 컬럼, 각 연도 컬럼을 직접 명시한다. 공란/중복 헤더, 누락된 매핑, 열 수 불일치, 중복 연도는 실패 처리. 실제 KOSIS 복합 통계표의 병합셀·복수 지표·분류 조합은 원자료 확인 후 별도 어댑터를 추가한다.

## 검수된 로컬 통계 조회
원문·정의·이용조건·수치·매핑·적재를 확인한 후 catalog의 dataset_id(기관코드:표ID), domain, population, survey_type, unit, dimensions, 기간, usage_rights, 공식 URL을 기록하고 담당자와 동료가 PR에서 검수한다.
`usage_rights`는 프로젝트 내부 상태 코드다: `analysis_allowed`, `redistribution_allowed`, `individual_rights_pending`, `restricted`. 전자의 두 상태만 분석 승인에 사용할 수 있다. 이 상태 코드는 KOSIS가 부여하는 공식 분류가 아니다.
검수 후 status를 approved_for_analysis로 설정한다. 이용조건 미확인, 표본/일반현황 구분 미확인, 모집단/단위/분류/기간 미확인 자료는 승인할 수 없다. 이는 팀 운영상 승인 기록이며 DB 자체 인증을 대체하지 않는다.
Streamlit에서 검수된 로컬 PostgreSQL 통계표 조회 선택 → 표 → 동일 계열 → 연도 필터. DB는 로컬 개발용만, 조회 트랜잭션은 읽기 전용. 합성 데이터는 별도 UI. 실제 KOSIS 값과 비교하기 전 분석 완료로 처리하지 않는다.
