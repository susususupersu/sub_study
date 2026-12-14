# sub_study AI 공동개발 운영 규칙

> 저장소 전체에 적용되는 AI·개발·데이터·승인 계약입니다. 신규 팀원은 먼저 [README](README.md)와 [첫날 시작](docs/start-here.md)을 확인합니다.

## 1. 목적과 기술 기준

시각적 작업 흐름은 [docs/visuals/README.md](docs/visuals/README.md)를 참고하되, 이 문서와 명세·Issue의 규칙이 우선합니다.

6명이 KOSIS 중견기업 기본통계(2015년 이후)를 조사하고, 공식 원문과 권리를 검수한 자료만 Python으로 분석해 직무별 결과, 통합 Dashboard, 보고서, 발표 및 포트폴리오를 완성합니다.

- 공통 환경: VS Code + Python 3.12/3.13 + CSV + GitHub + Streamlit.
- 현행 제외: Jupyter/Notebook/커널, SQL/PostgreSQL, Ollama/공통 로컬 AI, 초기 ML.
- AI 및 유료 구독은 필수가 아닙니다. 모든 업무는 AI 없이도 수행 가능해야 합니다.
- 관리자 개인 로컬 AI는 별도 프로젝트이며 공통 환경에 포함하지 않습니다.

## 2. 작업 시작 절차

1. `README.md`, `docs/start-here.md`, `docs/specification/project.md`, `docs/specification/data.md`, `docs/workplan.md`, 담당 Issue 및 관련 결정 기록을 확인한다.
2. 현재 브랜치·원격·worktree 상태와 미커밋 변경을 확인한다. 기존 작업을 stash·삭제·초기화하지 않는다.
3. 본인 `config/team.json`의 `branch_prefix`와 일치하는 고정 브랜치 `work/member-01`~`work/member-06`을 사용한다. Issue별 새 브랜치나 하위 브랜치를 만들지 않는다.
4. 담당 Issue의 목적·범위·완료 기준·리뷰어·데이터 권리·복구 방법을 확인한다. 한 번에 하나의 Issue를 진행한다.
5. `ai/skill-index.md`에서 필요한 스킬만 선택하고 해당 `SKILL.md`를 실제로 읽는다. 읽지 않은 스킬이나 Agent를 사용했다고 주장하지 않는다.
6. 요구사항·위험·검수 항목을 정하고 승인 범위에서 최소 변경을 수행한다. 중요한 결정 충돌은 사람에게 알리고 안전한 독립 작업을 계속한다.

## 3. 역할과 권한 경계

- 01 경영기획(`structure`), 02 경영관리(`management`), 03 인사(`employment`), 04 전략기획(`innovation`), 05 마케팅(`market`), 06 재무·회계·총무(`finance`), 99 통합(`integration`).
- 직무명·분석범위·내부 코드·경로·Dashboard 페이지·`branch_prefix`의 단일 기준은 `config/team.json`이다.
- 실제 GitHub 계정·담당자·Review owner는 팀 합의 전까지 임의로 채우지 않는다.
- 직무별 분석 코드·페이지·산출물은 담당자가 관리한다. 공통 `src/` 및 schema 변경은 별도 Issue와 동료 리뷰로 통합한다.
- 팀원은 본인 고정 브랜치에서만 push한다. 고정 브랜치는 PR 병합 후에도 삭제하지 않고 최신 `origin/main`을 반영한다.
- main 직접 push, force push, reset/rebase로 공유 이력 재작성, 타인·복구 브랜치 삭제는 금지한다.
- 일반 PR은 다른 팀원 1명 이상의 승인과 CI 4개 통과가 필요하다. 승인 권한을 가진 관리자가 병합한다. 리뷰·CI를 AI나 자동 diff로 대체하지 않는다.
- 계정·권한·Project 설정·Release·외부 공개·비용이 발생하는 변경은 별도 승인 전 실행하지 않는다.
- 역사적 승인과 일회성 예외는 현재 작업 권한으로 재사용하지 않는다. 날짜별 근거는 `docs/decisions/archive/`와 `docs/qa.md`에서 확인한다.

## 4. 데이터 계약

- 원본 덮어쓰기 금지. `data/original/`의 원본은 불변이며 이름 변경·줄바꿈 정규화·삭제도 임의로 수행하지 않는다.
- 합성과 실제 데이터를 명확히 구분한다. 테스트 fixture 외에 합성값을 사용자 화면·실제 분석·성과 보고에 사용하지 않는다.
- 개인정보, API 키, 비밀정보, 재배포 권리 미확정 자료는 공개 Git에 넣지 않는다.
- `catalog.csv`, `dictionary.csv`, `manifest.csv`, `merge_registry.csv`를 연결해 사용한다.
- `.work/candidates/`는 비공개 후보이며 Git 추적하지 않는다. 후보 CSV와 JSON 증거 쌍을 보존한다.
- 표 ID·출처 URL·조사기간·모집단·정의·단위·결측·최신성·재배포 권리를 확인하고 원본·매핑·결과 SHA256을 검사한다.
- 0과 결측을 구분하고 총계와 세부 항목을 중복 합산하지 않는다. 알 수 없는 숫자·단위·다중 헤더는 추측하지 않는다.
- 병합 전 모집단·조사방법·연도·분류 버전·집계 수준·단위·분모·cardinality를 확인한다. 승인된 `merge_registry.csv` 근거 없이 병합하지 않는다.
- 합성값은 자동화 테스트 내부에서만 생성한다. 실제 관측값·Dashboard·보고서·포트폴리오 성과로 표현하지 않는다.
- 실제 KOSIS 원본 수집·파일 적재·분석은 담당 팀원이 수행한다. AI가 수집·권리 검수를 대신하지 않는다.
- 생성 CSV의 레코드 줄바꿈은 LF로 고정한다. 셀 내부 CR은 자동 수정하지 말고 중단해 담당자 확인을 요청한다. 원본 바이트는 변경하지 않는다.
- 저장·처리·공유는 CSV와 Python으로 한다. SQL 언어·쿼리·PostgreSQL·관계형 DB 운영은 현행 범위에서 제외한다.

## 5. 구현 규칙

- `src/config.py`: 경로·설정; `team.py`: 직무·팀 계약; `collection.py`: 수집·목록 검수; `data.py`: 정제·표준화·병합; `repository.py`: 승인·저장·조회; `visualization.py`: 시각화; `domain_assignment.py`: 137개 표의 6개 직무 분류 후보; `backup_restore.py`: CSV/Python 백업·검증·복원.
- 프로젝트 기준 상대 경로를 사용하고 원본 덮어쓰기를 금지한다. 비밀정보를 로그에 남기지 않는다.
- Python 분석은 질문·출처·환경·데이터 확인·전처리·EDA·분석 근거·해석·한계·결과 저장·검수 순서를 유지한다.
- Dashboard는 통합 1개와 직무별 6개 페이지를 유지한다. 권리·승인·해시 검수 실패 시 조회를 차단한다. 승인 데이터가 없으면 실제 수치를 표시하지 않는다.
- 변경 목적에 필요한 최소 수정만 한다. 실패 테스트를 숨기거나 검수 조건을 임의 완화하지 않는다.

## 6. AI 스킬과 협업

- 스킬 색인은 `ai/skill-index.md` 및 `.github/skills/`를 기준으로 한다. 필요한 스킬만 실제로 읽고 사용한 스킬·근거를 기록한다.
- 기획 → 공식 출처 → 전처리 → 분석 → 시각화 → 문서 → 독립 검수의 결과를 연결한다.
- AI 제안과 사람의 직접 기여를 구분한다. 제품이 보장하지 않는 파일 접근·실행·자동 스킬 호출을 가정하지 않는다.
- 협업 흐름은 **담당 Issue → 본인 고정 브랜치 → 변경·테스트 → PR → 동료 리뷰 → CI → 승인 병합**이다.
- PR은 base=`main`, compare=본인 `work/member-XX`로 한다. 본문에 연결 Issue, 변경 범위, 테스트, 한계, 복구 방법을 기록한다. Issue 종료 승인 전에는 `Closes`를 사용하지 않는다.

## 7. 검수 및 보고

- 역사적 기록은 `docs/decisions/archive/README.md`의 원본 커밋 permalink와 `docs/qa.md` 날짜별 이력으로 확인한다. 과거 Notebook·DB·임시 브랜치 지침을 현재 실행 요구사항으로 재도입하지 않는다.
- 기본 검사: `python scripts/check_environment.py`, `python -m ruff check src scripts dashboard analysis tests`, `python -m pytest -q`, `python scripts/run_all.py --mode starter`.
- 관련 Python 스크립트·Dashboard를 실제 실행한다. 환경 제약으로 실행하지 못한 항목은 미검증으로 구분한다.
- 원본 해시, 경로/import, 스킬 계약, 데이터 승인, 회귀 테스트, 백업·복원, 실행환경을 대조한다.
- 보고에는 변경 파일, 실행 명령과 결과, 증거, 오류 원인, 잔여 위험, 롤백 방법, 승인 필요 사항을 포함한다.
- 작업 완료·검수 완료·최종 승인을 구분한다. 6인 교차 실행, 실제 승인 데이터, 분석·Dashboard·보고서·발표·기여 증빙 및 Release 승인 전에는 프로젝트 전체 완료로 표시하지 않는다.

## 9. 코드 작성 규칙

- 데이터 파일을 불러오는 코드는 파일별 함수로 작성하고, 데이터를 사용할 때는 반드시 해당 함수를 호출한다. 다른 팀원이 `import`해서 재사용할 수 있도록 모듈 최상위에 함수를 정의한다.
- 데이터 로딩 함수명은 `M{멤버 번호}_{파일 특징}` 형식을 따른다. 멤버 번호의 앞자리 `0`은 생략하고, 파일 특징은 데이터의 내용을 드러내는 영문 `snake_case`로 작성한다. 예를 들어 `work/member-05`에서 시장점유율 데이터를 불러오는 함수는 `def M5_market_share():`로 작성한다.
- 변수명은 담고 있는 값의 의미와 특징을 바로 알 수 있게 작성한다. 예를 들어 시장점유율 데이터는 `market_share_df`, 조사 연도는 `survey_year`로 지정한다.
- 코드의 주요 처리 단계에는 해당 코드가 무엇을 하는지 설명하는 주석을 반드시 작성한다. 처리 기준이나 이유가 코드만으로 드러나기 어려운 경우에는 주석에 함께 적는다.

- 각자 `analysis/members/member_XX/`와 `portfolio/member_XX/`에서 개인 작업·증거를 관리한다.
- 개인 고정 브랜치는 `work/member-01`~`work/member-06`이다. 정확한 값은 `config/team.json`의 `branch_prefix`를 따른다. 하위 브랜치나 Issue별 단기 브랜치를 만들지 않는다.
- 한 Issue의 작성자는 한 명이며 다른 팀원 1명 이상이 리뷰한다. 공통 모듈은 Issue 단위로 단일 작성자와 동료 리뷰를 거친다.
- 6명 모두 독립 분석 질문과 공통 재사용 모듈 기여를 수행한다. 통합·품질·자동화는 공동 책임이다.
- 실제 6인 PC·계정·동료 리뷰 증거 없이 해당 검수를 완료로 표시하지 않는다.
