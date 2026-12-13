# 6개 직무 단일 PC 데이터 셋업 운영 가이드

## 1. 목적과 현재 구축 범위

팀원 6명의 실제 PC 협업 검수 전, Windows PC 한 대에서 6개 직무의 데이터 수집 준비·원본 확인·매핑·표준화 후보 생성·품질검수를 수행할 수 있도록 구성한다.

- 137개 KOSIS 통계표 후보와 상세 메타데이터를 연결한 수집 대장 생성
- 직무별 원본 CSV 보관 폴더 및 YAML 매핑 폴더 생성
- 통계표별 매핑 템플릿을 선택적으로 생성
- CSV 원본을 읽기 전용으로 미리보기
- 기존 prepare_data.py를 이용해 비공개 표준화 후보 생성
- Streamlit 통합 대시보드에서 137개 통계표별 준비 상태·최신성 검수 건수·표별 최신 수록기간/확인일/공식 근거 확인

실제 KOSIS 관측값을 다운로드하거나 생성하지 않았다. AGENTS.md 및 Issue #9/#11의 현행 범위에 따라 실제 원본 수집·적재·분석은 팀원이 수행한다. 이 환경은 그 작업을 안전하게 지원한다.

## 2. 현재 데이터 현황

| 항목 | 현재 |
|---|---:|
| KOSIS 통계표 후보 | 137 |
| 고유 dataset_id | 137 |
| 직무 분류 후보 | 경영기획 18 / 경영관리 19 / 인사 19 / 전략기획 41 / 마케팅 27 / 재무·회계·총무 13 |
| 원본 CSV 확보 | 0 |
| 매핑 YAML | 0 |
| 표준화 후보 CSV | 0 |
| 최신성 검수 대기 | 137 |
| 분석 승인 및 manifest 등록 | 0 |

직무별 수량은 자동 분류 후보 건수다. 업무량 배분 또는 최종 분석 대상 승인으로 해석하지 않는다. 원문 상세 메타데이터의 관찰일은 2026-12-09이며, 현재 값·정의·모집단·단위·권리 확인을 대체하지 않는다. Dashboard의 최신성 검수 상태는 대장의 수동 검수값을 그대로 표시하며, pending 137건은 최신성을 확인했다는 뜻이 아니다.

## 3. 폴더 구조

```text
data/
  original/
    01_structure/<table_id>/source.csv
    02_management/<table_id>/source.csv
    03_employment/<table_id>/source.csv
    04_innovation/<table_id>/source.csv
    05_market/<table_id>/source.csv
    06_finance/<table_id>/source.csv
  reference/
    mapping.template.yaml
    01_structure/<table_id>.yaml
    02_management/<table_id>.yaml
    03_employment/<table_id>.yaml
    04_innovation/<table_id>.yaml
    05_market/<table_id>.yaml
    06_finance/<table_id>.yaml
  metadata/
    catalog.csv
    domain_assignment_candidates.csv
    kosis_domain_review_register.csv
    kosis_acquisition_register.csv
    dictionary.csv
    manifest.csv
    merge_registry.csv
  processed/                 # 승인된 표준 CSV만
.work/
  candidates/                 # 비공개 표준화 CSV + JSON 증거
analysis/
  00_data_setup.py
  01_structure/analysis.py ... 06_finance/analysis.py
```

- data/original은 로컬 전용이며 Git에 커밋하지 않는다. 원본 파일을 수정하지 않고 새 버전으로 보존한다.
- data/reference의 매핑 YAML은 코드·메타데이터 정의 파일이며 원본 통계값이 아니다.
- .work/candidates의 CSV/JSON은 검토 전 비공개 후보이며 Git 추적 대상이 아니다.
- data/processed에는 승인된 데이터만 저장한다.

## 4. 최초 실행

저장소 루트에서 가상환경을 활성화한 뒤:

```powershell
python scripts/setup_data_workspace.py init
python scripts/setup_data_workspace.py status
python scripts/setup_data_workspace.py refresh --dataset-id 115:DT_실제_TABLE_ID
python scripts/check_environment.py
```

init는 6개 직무 폴더와 수집 대장을 생성한다. 이미 존재하는 수집 대장과 파일은 덮어쓰지 않는다. 다시 실행해도 기존 데이터·매핑·대장을 수정하지 않는다. refresh는 `--dataset-id`로 선택한 본인 담당 표의 원본·매핑·후보 파일의 존재와 SHA256 상태만 대장에 반영하고, 다른 표의 행 및 사람이 작성한 검토 필드를 보존한다. `--all-local`은 전체 자료를 한 PC에서 관리하는 검수 환경에서만 명시적으로 사용한다. 다른 팀원 PC에만 있는 원본·후보의 부재를 분실로 판단하지 않는다. 동일 표는 담당자 한 명만 갱신하고, 최신 PR을 반영한 뒤 행별 변경을 검토한다. 로컬 상태 조회는 해당 PC의 파일 존재 여부이며 팀 전체 수집 실적이 아니다.

## 5. 통계표 원본 준비

1. data/metadata/kosis_acquisition_register.csv에서 dataset_id와 source_url을 확인한다.
2. 공식 KOSIS 통계표 화면에서 대상 표·연도·분류·항목·다운로드 조건을 확인한다.
3. CSV를 해당 표의 raw_relative_path에 source.csv 이름으로 저장한다. 파일을 열어 다시 저장하거나 편집하지 않는다.
4. 원문 다운로드 조건, 다운로드 시점, 인코딩, 헤더 행 수, 단위·분류·결측 표시를 별도로 기록한다.
5. `python scripts/setup_data_workspace.py refresh --dataset-id 115:DT_실제_TABLE_ID`에서 본인 담당 표의 실제 ID를 지정해 원본 수령 상태와 SHA256을 기록한다.
6. 표 ID, 수록기간, 모집단, 조사방식, 단위가 확인되지 않으면 매핑 및 분석을 보류한다.
7. 최신성 검수는 과거 메타데이터 관찰일과 분리해 기록한다. `transmission_date`는 원문에 표시된 자료 전송일이며, 사람이 현재 KOSIS에서 확인한 최신 수록기간은 `latest_period_verified`에 별도로 기록한다.
8. `currentness_review_status`는 pending / verified / update_required / unavailable / discontinued 중 하나로 관리한다. pending이 아닌 상태에는 검수일, 검수자, 대상 통계표의 orgId/table_id가 일치하는 공식 KOSIS URL을 기록하고 verified/update_required에는 최신 수록기간도 기록한다.
9. `python scripts/setup_data_workspace.py status`에서 최신성 검수 상태별 건수를 확인한다. `refresh` 실행은 이 수동 검수 필드를 보존한다.

공식 KOSIS: https://kosis.kr/
CSV 다운로드 안내: https://sso.kosis.kr/civilComplaint/kosisGuideIndex.do?q_no=4

## 6. 매핑 파일 생성 및 원본 미리보기

선택한 통계표 한 건만 템플릿을 생성한다. 아래 ID는 명령 형식 예시이며, 실제 사용 시 대장에서 확인한 ID로 바꾼다.

```powershell
python scripts/setup_data_workspace.py mapping-template --dataset-id 115:DT_실제_TABLE_ID
python scripts/setup_data_workspace.py inspect --dataset-id 115:DT_실제_TABLE_ID
```

인코딩 또는 구분자·다중 헤더가 다르면 다음처럼 명시한다.

```powershell
python scripts/setup_data_workspace.py inspect --dataset-id 115:DT_실제_TABLE_ID --encoding cp949
python scripts/setup_data_workspace.py inspect --dataset-id 115:DT_실제_TABLE_ID --delimiter tab --header-rows 2
```

미리보기는 헤더와 일부 행만 읽는다. 원본은 수정하지 않으며, 열의 의미를 자동 추정하지 않는다. 매핑 템플릿의 placeholder는 의도적으로 실행 불가능한 상태다. 실제 CSV와 KOSIS 원문 정의를 확인해 다음을 채워야 한다.

- year, value의 원본 열
- population_code, classification_version, grain, dimension_key, metric_code, unit
- 표별 결측 코드와 의미
- 연도별 가로형 표라면 layout=annual_wide, header_rows, id_columns, year_columns

한 항목이 원본 열이 아니라 표 전체에 공통으로 적용되는 상수임을 원문으로 확인한 경우에만 mapping에서 constants로 옮긴다. 모르는 값은 추측하지 않는다.

## 7. 표준화 후보 생성

매핑을 완성하고 원문과 대조한 뒤에만 실행한다.

```powershell
python scripts/prepare_data.py --input data/original/01_structure/DT_실제_TABLE_ID/source.csv --mapping data/reference/01_structure/DT_실제_TABLE_ID.yaml --output-name DT_실제_TABLE_ID_v001.csv
```

실행 결과:
- .work/candidates/<output-name>: 표준화 CSV 후보
- 같은 이름의 .json: 원본·매핑·후보 SHA256, 행 수, dataset_id, 검토 대기 상태

후보 생성은 승인이나 분석 공개를 뜻하지 않는다. 원본·매핑·후보 해시와 행 수, 중복 KEY, 결측 사유, 단위, 모집단, 기간을 검토해야 한다.

## 8. 승인 및 분석 연결

현재 catalog 137개는 모두 listed_metadata_pending, usage_rights는 individual_rights_pending이다. 따라서 지금은 실제 통계 분석용 승인 자료가 0개다.

- 단위·모집단·조사방법·분류·수록기간·이용권리 확인 전 catalog 승인 금지
- 후보 검수 전 data/processed로 이동 금지
- 승인 후에도 manifest의 dataset_id, 상대 경로, source_url, SHA256, release_version 등록 필요
- Python 스크립트 및 Dashboard는 기존 approved_catalog/query_table 검증을 통과한 자료만 조회
- merge_registry에서 모집단·집계 수준·분류·단위·분모·카디널리티를 승인하기 전 분야 간 병합 금지

## 9. 단일 PC 6개 직무 작업 방식

- 6개 직무는 각자 폴더와 Python 스크립트을 분리한다.
- 실제 GitHub 계정과 담당자 배정은 팀 회의에서 결정한다.
- 이 PC에서는 각 직무의 원본·매핑·후보 경로를 분리해 순차적으로 처리할 수 있다.
- 개인별 독립 PC, 권한, 동료 PR 리뷰, 교차 실행은 아직 검수하지 않았으며 팀 작업 시 별도로 진행한다.

## 10. 현행 기술·보안 제한

- CSV/Python, VS Code/Python, Streamlit/Plotly 사용
- SQL, PostgreSQL, 관계형 DB 운영·접속·적재·백업은 제외
- API key는 .env 로컬 파일에만 저장하며 Git에 커밋하지 않는다. 현재 .env와 KOSIS_API_KEY는 설정되지 않았고, 이 작업은 API 호출·다운로드를 하지 않았다.
- 원본·권리 미확정 데이터는 외부 공개하거나 Git에 올리지 않는다.
- 실제 통계값이 없으면 수치·그래프·KPI를 생성하지 않는다.


## 2026-12-12 최종 실행환경 변경
공통 개발환경은 VS Code + Python 3.12/3.13 + Git + CSV + Streamlit이다. Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI는 공통·개인 작업공간의 필수 구성에서 제외한다. 기존 notebooks/ 21개 파일은 2026-12-13 E 승인에 따라 활성 트리에서 제외하며, 이전 Git 이력과 검증된 백업에 원본을 보존한다. 신규 작업은 analysis/ 아래 .py 파일로 진행한다. 모든 작업은 AI 없이 실행 가능해야 한다. 무료 AI는 선택 사항이고, 관리자 개인 로컬 AI는 별도 프로젝트로만 사용한다. 외부 AI에 미승인 원본·비밀을 보내지 않는다.
