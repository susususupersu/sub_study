# 데이터 처리 및 승인 흐름

실제 KOSIS 원본 수집·파일 적재·분석은 담당 팀원이 수행한다. AI는 CSV/Python 처리 환경, 데이터 규격, 검수 도구를 준비하며 실제 통계값을 생성하지 않는다.

## 단일 PC 데이터 셋업

먼저 [6개 직무 데이터 셋업 가이드](data-workspace.md)를 확인한다.

```powershell
python scripts/setup_data_workspace.py init
python scripts/setup_data_workspace.py status
```

원본 CSV를 data/original/<직무폴더>/<table_id>/source.csv에 보관한다. 원본은 수정하지 않고 Git에 커밋하지 않는다. 통계표별 YAML 매핑은 공식 KOSIS 원문과 실제 헤더를 확인한 후 생성·완성한다.

## 표준화 후보 생성

```powershell
python scripts/prepare_data.py --input data/original/01_structure/<table_id>/source.csv --mapping data/reference/01_structure/<table_id>.yaml --output-name <table_id>_v001.csv
```

- mapping에는 dataset_id: "115:DT_..."와 constants.table_id: "DT_..."를 각각 기록한다. dataset_id는 org_id:table_id, table_id는 KOSIS 원문 ID다.
- .work/candidates/의 CSV와 JSON은 비공개 후보다. 기존 파일을 덮어쓰지 않고 버전 이름을 새로 사용한다.
- 승인 catalog의 표 ID·출처 URL·조사기간·모집단·정의·단위 및 재배포 권리를 확인하고 원본/매핑/결과 SHA256을 검수한다.
- 검수된 후보만 명시적 승인 플래그로 로컬 data/processed/에 게시한다. 게시 뒤 manifest에 dataset_id, 상대 경로, 출처 URL, SHA256을 별도로 등록해야 조회할 수 있다.
- 실제 팀 운영에서는 각 후보를 다른 팀원이 검토하고 PR에 근거를 남긴다. 실제 데이터는 이 인수인계 작업에서 수집·적재하지 않는다.

## 병합 승인

merge_registry.csv는 좌·우 dataset_id, 세미콜론 구분 키, 모집단/집계 수준/분류/단위/분모 검토, cardinality, status=approved, reviewer, reason을 포함해야 한다. checked_merge()는 해당 행과 좌·우 ID·키가 정확히 일치해야 실행한다. 허용 cardinality는 one_to_one / one_to_many / many_to_one이며 many_to_many는 차단한다.

## 데이터 경로

data/original/01_structure~06_finance는 직무별 원본 작업 위치다. catalog의 137개 후보는 관측값이 아닌 통계표 목록이다. manifest, dictionary, merge_registry는 빈 계약으로 시작하며 팀원이 실자료 검수 후 채운다. 테스트 값은 테스트 코드·임시 디렉터리에서만 생성하고 추적 CSV/Python 스크립트/Dashboard에는 남기지 않는다.


## 2026-12-12 최종 실행환경 변경
공통 개발환경은 VS Code + Python 3.12/3.13 + Git + CSV + Streamlit이다. Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI는 공통·개인 작업공간의 필수 구성에서 제외한다. 기존 notebooks/ 21개 파일은 2026-12-13 E 승인에 따라 활성 트리에서 제외하며, 이전 Git 이력과 검증된 백업에 원본을 보존한다. 신규 작업은 analysis/ 아래 .py 파일로 진행한다. 모든 작업은 AI 없이 실행 가능해야 한다. 무료 AI는 선택 사항이고, 관리자 개인 로컬 AI는 별도 프로젝트로만 사용한다. 외부 AI에 미승인 원본·비밀을 보내지 않는다.
