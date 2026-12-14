# sub_study AI 공동개발 운영 규칙

## 1. 목적과 적용 범위
6명이 4주간 KOSIS 중견기업 기본통계(2015년 이후)를 조사하고, 팀원이 확보·검수한 데이터만 Python으로 분석하여 회사 직무별 Python 스크립트, 통합 Dashboard, 보고서, 발표 및 포트폴리오를 완성한다. 초기 ML은 제외한다. SQL 언어·쿼리·학습과 PostgreSQL 및 관계형 DB 운영·접속·적재·백업은 전면 제외한다. 이 파일은 저장소 전체에 적용한다.

## 2. 작업 시작
1. README.md, docs/specification/project.md, docs/specification/data.md, docs/workplan.md, 해당 Issue와 최신 결정 기록을 확인한다.
2. 현재 branch/status, 변경 대상, 원본 상태, 완료 기준을 확인한다. 미커밋 변경을 보존한다. 신규 브랜치 생성 전 원격 이름 공간 충돌을 확인한다. PR #44 병합 전 실제 분석 브랜치 생성을 보류하며, 기존 브랜치 이름 변경·삭제로 충돌을 임의 해결하지 않는다.
3. ai/skill-index.md에서 필요한 스킬만 선택하고 해당 SKILL.md를 실제로 읽는다. 사용한 스킬 및 근거를 기록한다. 읽지 않은 스킬이나 Agent를 사용했다고 주장하지 않는다.
4. 요구사항, 위험, 검수 항목을 정하고 승인 범위에서 구현한다. 중요한 결정 충돌은 사람에게 알리고 독립 작업을 계속한다.

## 3. 역할과 권한 경계
- 모든 팀원은 담당 분석자이자 공통 모듈 기여자다. 실제 계정과 담당자 배정은 팀 합의 후 확정한다.
- 회사 직무: 01 경영기획(structure), 02 경영관리(management), 03 인사(employment), 04 전략기획(innovation), 05 마케팅(market), 06 재무·회계·총무(finance), 99 통합(integration).
- 직무명·분석범위·내부 코드·경로·branch_prefix의 단일 기준은 config/team.json이다.
- 직무별 Python 스크립트, Dashboard 페이지, outputs는 각 담당자가 관리한다. 공통 src 및 schema 변경은 별도 Issue와 동료 리뷰를 거친다.
- 2026-12-11 사용자 승인은 새 작업 브랜치 생성, 해당 브랜치의 커밋·push·PR 작성, 확인된 임시 테스트 산출물의 활성 저장소 정리를 허용한다.
- 2026-12-11 별도 사용자 승인은 Issue #7, #8, #9, #11~#20의 본문·제목 정비, Issue #13 Area Label 정정, 신규 Issue #45 생성, Milestone #3~#8 설명 및 #6 제목 변경을 허용했다. Issue #10/#21/#23, Organization Project #1, main 병합, 계정·권한, 기존 PR·브랜치 삭제, Release 및 외부 공개는 이 승인에 포함되지 않는다.
- main 직접 push, force push, reset으로 이력 재작성, 기존 팀원·복구 브랜치 삭제, 기존 PR 병합·닫기, Project/권한 변경, Release 및 외부 공개는 별도 절차와 승인이 필요하다.
- 기존 커밋·PR·팀원 기여는 일반 커밋으로 보존한다. 파일 삭제는 새 커밋에 기록하며 과거 이력을 재작성하지 않는다.

## 4. 데이터 계약
- data/original 원본 불변; 권리 미확정 자료, 개인정보, API 키는 공개 Git에 넣지 않는다.
- data/metadata/catalog.csv, dictionary.csv, manifest.csv, merge_registry.csv를 연결한다.
- .work/candidates는 비공개 후보이며 Git 추적하지 않는다. CSV와 JSON 증거 쌍을 보존한다.
- 승인된 catalog의 표 ID, 출처 URL, 조사기간, 모집단, 정의, 단위 및 재배포 권리를 확인하고 원본/매핑/결과 SHA256을 검사한다.
- 표준 관측값의 키와 결측 규칙은 src/data.py 계약을 따른다. 0과 결측을 구분하고 총계와 세부 항목을 중복 합산하지 않는다.
- 병합 전 모집단, 조사방법, 연도, 분류 버전, 집계 수준, 단위, 분모 및 cardinality 검수. 미승인 병합 금지.
- 합성과 실제 통계를 명확히 구분한다. 합성 값은 자동화 테스트 내부에서만 생성한다. 실제 통계와 혼동될 수 있는 합성 CSV, Python 스크립트 실습, Dashboard 데모 데이터를 활성 데이터 경로에 두지 않는다.
- 실제 KOSIS 원본 수집·파일 적재·분석은 팀원이 수행한다. AI는 데이터 수집을 대신하지 않는다.
- 생성 CSV는 LF로 고정하고 셀 내부 CR은 출력 전 차단한다. 담당자의 검토 없이 원본이나 셀 내용을 변환하지 않는다.
- 데이터 저장·처리·공유는 CSV와 Python 기반으로 한다. SQL 언어·쿼리, PostgreSQL 및 관계형 DB 운영은 현행 프로젝트에서 전면 제외한다.

## 5. 구현 규칙
- src/config.py: 경로/설정; team.py: 직무·팀 계약; collection.py: 수집 및 목록 검수; data.py: 정제·표준화·병합; repository.py: 승인·저장·조회; visualization.py: 시각화; domain_assignment.py: 137개 표의 6개 직무 분류 후보 생성; backup_restore.py: CSV/Python 자료의 로컬 백업·검증·복원.
- 원본 덮어쓰기 금지, copy() 활용, 경로는 프로젝트 기준 상대 경로. 비밀정보를 로그에 기록하지 않는다.
- Python 스크립트은 목적, 질문, 출처, 환경, 데이터 확인, 전처리, EDA, 적합한 분석, 해석, 한계, 결과 저장, 검수 순서를 유지한다.
- Dashboard는 통합 1개와 회사 직무별 6개를 분리한다. 권리 또는 검수 실패 시 조회 거부; 수치와 단위를 표시한다. 승인 데이터가 없으면 실제 수치를 표시하지 않는다.
- 변경 목적에 필요한 최소 수정만 한다. 테스트 실패를 숨기거나 검수 조건을 임의 완화하지 않는다.

## 6. AI 스킬과 협업
스킬 선택은 ai/skill-index.md 및 .github/skills의 5개 대분류를 기준으로 한다. 기획→출처→전처리→분석→시각화→문서→검수의 결과를 연계한다. AI 제안과 사람의 직접 기여를 구분하고, 검증되지 않은 자동 호출을 주장하지 않는다.
Issue→단기 branch→로컬 수정→테스트→PR→동료 리뷰→CI→승인 후 병합. 원격 수정은 사용자 승인된 작업 브랜치에서만 수행하고 main 보호 규칙을 우회하지 않는다.

## 7. 검수 및 보고
- 활성 트리에서 제외한 과거 결정·배포·실습 자료는 `docs/decisions/archive/README.md`의 원본 커밋 permalink로 확인한다. 과거 기록을 활성 소스에 복사해 재도입하지 않는다.
- python -m pytest, python scripts/check_environment.py, python scripts/run_all.py --mode starter
- 관련 Python 스크립트과 Dashboard를 실제 실행; 환경이 막히면 별도 미검증으로 기록.
- 원본 해시, 경로/import, 스킬 계약, 데이터 승인, 회귀 테스트, 백업/복원, 실행환경을 대조한다.
- 보고: 변경 파일, 실행 명령과 결과, 증거, 오류 원인, 잔여 위험, 롤백 방법, 승인 필요 사항. 실제 수행/검수/최종 승인을 구분한다.
- 최종 완료는 6인 교차 실행, 실제 승인 데이터, 분석·Dashboard·보고서·발표·기여 증빙 및 Release 승인까지다. 폴더 개편만으로 종료하지 않는다.

## 8. 6인 작업 계약
- config/team.json은 확정 직무명·분석범위·내부 코드·독립 공간의 단일 기준이다. 실제 계정은 배정 전 비워 둔다.
- 각자 analysis/members/member_XX, portfolio/member_XX에서 작업. 개발은 본인 고정 브랜치 `work/member-01`~`work/member-06`(config/team.json의 branch_prefix 정확한 값)에서 진행한다. 한 번에 한 Issue를 작업하고 PR 병합 후에도 브랜치를 유지하며 최신 main을 반영한다. 직무별 Python 스크립트과 공통 모듈은 Issue 단위 단일 작성자 및 동료 리뷰로 통합.
- 6명 모두 독립 분석 질문과 모듈 기여를 맡는다. 통합·품질·자동화는 공동 책임이며 Dashboard는 통합 1+직무별 6페이지다.
- 6인 이상의 실제 증빙 없이 최종 완료를 표시하지 않는다.


## 2026-12-12 최종 실행환경 변경
공통 개발환경은 VS Code + Python 3.12/3.13 + Git + CSV + Streamlit이다. Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI는 공통·개인 작업공간의 필수 구성에서 제외한다. 기존 notebooks/ 21개 파일은 2026-12-13 E 승인에 따라 활성 트리에서 제외하며, 이전 Git 이력과 검증된 백업에 원본을 보존한다. 신규 작업은 analysis/ 아래 .py 파일로 진행한다. 모든 작업은 AI 없이 실행 가능해야 한다. 무료 AI는 선택 사항이고, 관리자 개인 로컬 AI는 별도 프로젝트로만 사용한다. 외부 AI에 미승인 원본·비밀을 보내지 않는다.

## 9. 변수·함수·클래스 명명 규칙

### 9.1 기본 원칙
- 이름만 보고 데이터의 의미와 코드의 역할을 파악할 수 있어야 한다.
- Python 코드의 변수명·함수명·클래스명은 영어로 작성한다. 한글 발음 표기나 의미가 불명확한 축약어는 사용하지 않는다.
- 같은 개념에는 프로젝트 전체에서 같은 단어를 사용한다. 동일한 대상을 파일마다 다른 이름으로 부르지 않는다.
- 변수는 명사형, 함수는 동사형으로 작성한다.
- 짧은 이름보다 역할이 명확한 이름을 우선하되, 불필요하게 긴 문장은 피한다.
- 기존 프로젝트에 이미 정착된 이름이 있으면 먼저 의미와 사용 범위를 확인한다. 의미를 확인하지 않고 일괄 치환하지 않는다.

### 9.2 Python 명명 형식
| 대상 | 명명 형식 | 예시 |
|---|---|---|
| 패키지·모듈 | snake_case | data_loader.py |
| 변수 | snake_case | event_count |
| 함수·메서드 | snake_case | load_event_data() |
| 클래스 | PascalCase | EventDataLoader |
| 상수 | UPPER_SNAKE_CASE | DEFAULT_DATA_PATH |
| 내부 전용 함수·변수 | 앞에 밑줄(_) | _validate_columns() |

- Python에서는 변수와 함수에 camelCase를 사용하지 않는다.
- 상수는 실행 중 변경하지 않는 설정값에만 사용한다.
- 밑줄 하나로 시작하는 이름은 모듈 내부 구현용이라는 의미로 사용한다. 실제 접근 제한이 되는 것으로 오해하지 않는다.

### 9.3 변수명 작성 규칙
1. **대상 + 상태 또는 역할** 순서로 작성한다.
   - 원본 이벤트 데이터: raw_events_df
   - 정제된 이벤트 데이터: cleaned_events_df
   - 일별 요약 데이터: daily_summary_df
   - 전환율: conversion_rate
2. 단일 값은 단수형, 여러 값을 담는 목록·집합·데이터프레임은 복수형을 사용한다.
   - 단일 사용자: user
   - 사용자 목록: users
   - 이벤트 데이터프레임: events_df
3. 데이터프레임은 의미 있는 대상명 뒤에 _df를 붙인다. df 하나만으로 여러 데이터프레임을 구분하지 않는다.
4. 역할이 드러나는 접미사를 일관되게 사용한다.
   - 파일·폴더 경로: _path, _dir
   - 개수: _count
   - 비율(0~1): _rate 또는 _ratio 중 의미에 맞게 선택
   - 백분율(0~100): _pct
   - 날짜: _date
   - 시각·타임스탬프: _at
   - 초·분 단위 시간: _seconds, _minutes
5. 불리언 변수는 상태를 질문하는 형태로 작성한다.
   - is_valid, has_permission, can_retry, should_update
   - True/False로 해석할 수 없는 이름은 피한다.
6. 의미가 불분명한 이름을 사용하지 않는다.
   - 지양: data, temp, result, value, obj, flag, cnt, info
   - 권장: raw_events_df, cleaned_events_df, conversion_rate, is_valid, event_count
7. x, y는 수학식·그래프의 축처럼 의미가 명확한 짧은 범위에서만 사용한다. i, j는 반복문의 인덱스처럼 관례가 분명한 경우에만 사용한다.

### 9.4 함수명 작성 규칙
함수명은 **동사 + 대상** 구조를 기본으로 한다. 함수 이름만으로 어떤 작업을 수행하는지 알 수 있어야 한다.

| 동사 | 역할 | 예시 |
|---|---|---|
| load | 파일·데이터를 읽어 메모리에 적재 | load_event_data() |
| fetch | 외부 서비스·원격 원천에서 가져오기 | fetch_kosis_data() |
| read | 파일이나 입력 내용을 읽기 | read_config_file() |
| clean | 오류·결측·불필요한 값 정리 | clean_event_data() |
| normalize | 값의 범위·형식 표준화 | normalize_column_names() |
| validate | 규칙·조건 검증 | validate_required_columns() |
| calculate | 수치·지표 계산 | calculate_conversion_rate() |
| aggregate | 그룹별 집계 | aggregate_daily_events() |
| build | 여러 요소를 조합해 결과 객체 구성 | build_analysis_summary() |
| create | 새로운 객체·구조 생성 | create_output_directory() |
| plot | 그래프 생성 | plot_daily_event_counts() |
| save | 파일로 저장 | save_analysis_result() |
| export | 다른 형식·시스템으로 내보내기 | export_summary_to_csv() |
| format | 출력·표시 형식 정리 | format_metric_summary() |

- 함수 하나는 하나의 명확한 책임을 수행한다. 여러 작업이 필요하면 작은 함수로 나누고 상위 함수에서 순서대로 호출한다.
- 함수명과 실제 동작이 일치해야 한다. 데이터를 저장하는 함수에 calculate라는 이름을 붙이지 않는다.
- 파일 저장, 삭제, 외부 전송, 데이터 변경 등 부수 효과가 있는 작업은 save, delete, send, update, write 등 동작이 드러나는 동사를 사용한다.
- get은 단순 조회·접근에만 사용한다. 파일 읽기, 계산, 네트워크 요청 등 여러 작업을 숨기는 이름으로 사용하지 않는다.
- is_로 시작하는 함수는 불리언을 반환한다. validate_ 함수는 조건을 검증하고 실패 시 명확한 예외 또는 검증 결과를 제공한다. 실패를 조용히 무시하지 않는다.
- calculate_ 함수는 계산 결과를 반환하고, 별도 요청이 없다면 파일 저장이나 전역 상태 변경을 함께 수행하지 않는다.

### 9.5 함수 매개변수와 반환값
- 매개변수도 역할이 드러나도록 작성한다.
  - 권장: input_path, output_path, event_df, target_column, group_columns, start_date
  - 지양: x, arg, val, obj, data1
- 입력값과 출력값의 역할이 다르면 input_과 output_을 사용해 구분한다.
- 함수의 반환값은 호출자가 무엇을 받는지 예측할 수 있어야 한다.
- 가능한 경우 Python 타입 힌트를 작성한다.
- 계산 함수, 검증 함수, 저장 함수의 책임을 혼합하지 않는다.

### 9.6 프로젝트 공통 용어
| 용어 | 의미 | 사용 예시 |
|---|---|---|
| raw | 원본·미가공 | raw_events_df |
| cleaned | 오류·불필요한 값 정리 완료 | cleaned_events_df |
| normalized | 형식·범위 표준화 완료 | normalized_data_df |
| filtered | 조건에 따라 추출 완료 | filtered_events_df |
| aggregated | 그룹별 집계 완료 | aggregated_daily_df |
| summary | 핵심 결과 요약 | analysis_summary |
| count | 개수 | visitor_count |
| rate | 0~1 범위의 비율 | conversion_rate |
| pct | 0~100 범위의 백분율 | conversion_pct |

동일한 개념을 cleaned와 processed처럼 임의로 혼용하지 않는다. 새 용어가 필요하면 기존 용어와 의미가 겹치는지 먼저 확인하고 프로젝트 전체에서 일관되게 사용한다.

### 9.7 잘못된 이름과 권장 이름
| 지양하는 이름 | 권장하는 이름 | 개선 이유 |
|---|---|---|
| df | raw_events_df | 어떤 데이터인지 명확함 |
| data | cleaned_customer_df | 데이터의 대상과 상태가 드러남 |
| cnt | visitor_count | 무엇을 세는지 명확함 |
| flag | is_valid | 참·거짓의 의미가 명확함 |
| rate | conversion_rate | 어떤 비율인지 명확함 |
| process_data() | clean_event_data() | 실제 수행 작업이 드러남 |
| do_analysis() | calculate_conversion_rate() | 구체적인 분석 책임이 드러남 |
| save() | save_analysis_result() | 저장 대상이 명확함 |
| get_data() | load_event_data() | 가져오는 데이터와 동작이 명확함 |

### 9.8 기존 코드의 이름 변경 절차
기존 코드의 변수명·함수명을 통일할 때는 다음 순서를 따른다.

1. 변경 대상 파일과 현재 이름, 실제 역할을 확인한다.
2. 기존 이름과 새 이름의 대응표를 작성한다.
3. 해당 이름을 사용하는 import, 함수 호출부, 테스트, 문서, 설정 파일을 검색한다.
4. 변수명·함수명 변경과 데이터 처리 로직 변경을 분리한다. 이름 변경만으로 계산 결과나 실행 동작이 달라져서는 안 된다.
5. 관련 참조를 모두 갱신한 후 테스트와 실제 실행으로 확인한다.
6. CSV 컬럼명, 데이터 계약, 설정 키, CLI 인자, 외부 API 등 다른 프로그램과 연결된 공개 인터페이스는 내부 변수명과 구분한다. 이러한 인터페이스 변경은 별도 영향 분석과 사용자 승인을 거친다.
7. 작업 결과에 변경 전 이름 → 변경 후 이름, 수정 파일, 실행한 검증과 결과를 기록한다.

### 9.9 AI 코딩 에이전트 준수 사항
- 새로 작성하거나 수정하는 Python 코드에는 이 명명 규칙을 적용한다.
- 기존 코드의 이름이 규칙과 다르더라도 현재 작업 범위와 무관한 파일까지 임의로 일괄 변경하지 않는다.
- 이름만 바꾸는 작업에서는 계산식, 데이터 구조, 실행 순서, 결과값을 임의로 변경하지 않는다.
- 이름의 의미가 불명확하면 추측해서 변경하지 말고 사용 위치와 실제 역할을 확인한다.
- 최종 보고에는 명명 규칙 적용 여부, 변경한 이름의 대응표, 테스트 결과를 포함한다.
