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
