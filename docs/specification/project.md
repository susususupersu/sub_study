# 통합 구축 및 운영 명세 — 2026-12-10 인수인계 반영

> 최신 결정이 아래 역사적 v3.0보다 우선한다. 이 문서 변경은 구현 승인이나 완료 선언이 아니다. 기존 코드·구조는 유지한다.

# 5. 기존 데이터 흐름과 새 사용자 결정의 차이

## 5.1 과거 v1.0 흐름(현재 기준으로는 구형)

KOSIS → raw → interim → processed → PostgreSQL → 분야별 Notebook/SQL →
Dashboard → outputs → portfolio

이는 v1.0 당시 PostgreSQL을 운영 DB로 고려한 흐름이며 최신 사용자
결정으로 대체된다.

## 5.2 최신 승인 방향(최종 명세에서 상세화)

KOSIS 공식 목록·상세정보 → 데이터 카탈로그 및 권리·정의 검수 → 허용된
원본 파일 `data/original/` → Python 기반 정제·표준화(임시 작업 산출물은
영구 `interim/` 폴더로 운영하지 않음) → 검수된 `data/processed/` →
분야별 Notebook 및 통합 Notebook → Git 저장소 데이터 선택형 Dashboard →
`outputs/` 분야별 표·그래프·보고서 → `portfolio/` 팀·개인 성과 증거

유지: - `data/processed/` - `data/reference/` - metadata
총괄현황·dictionary·manifest·merge registry 등은 실제 스키마 검토 후
유지·개정.

변경 방향: - `raw/` → `original/` - `interim/` 제거 - SQL/PostgreSQL
운영·적재 제거 - `src/` 5개 모듈 구조로 정리 - Dashboard는 Git
저장소에서 분류된 데이터를 선택.

데이터 공개 정책: - 원본 CSV를 모두 Public GitHub에 올린다는 뜻이
아니다. - 공식 이용조건·재배포 권리·개인정보·파일 크기·민감정보를 확인한
뒤 승인된 데이터만 커밋한다. - 권리 미확정 원본은 저장소 공개하지
않는다. - 데이터 파일은 출처·통계표 ID·수집 시각·원본 해시·버전·권리
상태와 연결한다.

------------------------------------------------------------------------

# 6. 사용자 승인 완료된 저장소 구조 개편 결정

아래는 최근 대분류별 검토에서 사용자가 직접 결정한 내용이다. 미선택은
승인되지 않은 것이다.

## 6.1 scripts

-   Tracking 처리 `delete_pair`.
-   DB 파일 이동 채택.
-   scripts 평면 구조 채택.
-   README 유지.
-   SQL 서버 및 적재 제거.
-   KOSIS 수집·전처리 등 기존 핵심 기능을 새 구조에서 보존할지 상세
    명세에서 추적.

## 6.2 tests

-   flat 구조.
-   Dashboard replace.
-   스킬 검수 dynamic.
-   AGENTS.md를 정확하게 작성.
-   기존 테스트의 합성 fixture와 실제 데이터 검수를 구분.

## 6.3 notebooks

-   `00_environment` 유지.
-   5개 분야 Notebook 분리.
-   SQL 셀 Python 기반으로 대체.

## 6.4 dashboard

-   기존 Dashboard 교체.
-   5개 분야 작업공간 정확히 분리.
-   Git 저장소에서 분야별 분류된 데이터를 선택.
-   CSV 직접 업로드를 기본 흐름으로 하지 않음.
-   LLM 전처리·Dashboard 제작 지원.
-   동시 작업 충돌 방지, 사용자 편의성, 테스트·오류 수정·재검수 반영.

## 6.5 database

-   PostgreSQL 운영 파일 9개 삭제 후보 채택.
-   SQL 학습 파일 삭제.
-   SQL 운영·적재 체계 제거.
-   과거 테스트 증거는 보존과 현행 기능을 구분.

## 6.6 src

단일 패키지 5개 모듈: - `config.py` - `collection.py` - `data.py` -
`repository.py` - `visualization.py`

## 6.7 docs

Specification: 중복 문서 통합, 최소 문서 유지. Guides 결정: -
`cloud-db-comparison.md` 삭제 - `data-processing.md` 전면 개정 -
`data-rights.md` 유지·개정 - `data-start-gate.md` →
`data-acquisition.md` 통합 - `database.md` 삭제 - `git-lab.md`, `git.md`
→ `git-workflow.md` 통합 - `github-admin.md` 유지·개정 -
`kosis-catalog.md`, `kosis-web-inventory.md` → `data-acquisition.md`
통합 - `organization-project.md` → `github-admin.md` 통합 - `restore.md`
→ `setup.md` 통합 방향 - `sql-lab.md` 삭제 - `ai.md` 유지·개정 -
`first-meeting.md` 미선택·보류 - `setup.md` 자체 미선택·보류

중요 미결정: - `restore.md` 내용을 `setup.md`에 통합하기로 했으나
`setup.md` 자체는 미선택이다. `setup.md` 수정 여부는 사용자 확인 전
결정하지 않는다. - `docs/templates/report.md` 미선택·수정 금지. -
`docs/templates/presentation.md` 유지·전면 개정 승인. - `start-here.md`
및 `workplan.md` 전면 개정 승인. - `qa.md` 역사적 이력 보존 + 현행
검수표 추가 승인. - `docs/decisions`는 B안, 표준형 통합 문서. 11개 원문
모두 보존하고 archive 원문으로 남긴다. - 통합 대상 원문:
`2026-12-08.md`, `2026-12-08-followup.md`, `2026-12-08-ci-fix.md`,
`2026-12-08-data-import.md`, `2026-12-08-full-inventory.md`,
`2026-12-08-restore.md`, `2026-12-08-starter-gate.md`,
`2026-12-08-training.md`, `2026-12-08-web-inventory.md`,
`2026-12-08-wide-preview.md`, `2026-12-08-windows-discovery.md`. - 후보
통합 문서 `docs/decisions/decision-log.md`. - Release 문서 원문과
v0.1.0/v0.1.1 증거 보존.

## 6.8 .github

Issue templates 및 PR template, Copilot 지침 6개 모두 개편: -
`ISSUE_TEMPLATE/analysis.md`: 분석 전용. - `ISSUE_TEMPLATE/bug.md`: 오류
재현 전용. - `ISSUE_TEMPLATE/data.md`: 데이터 전용. -
`ISSUE_TEMPLATE/task.md`: 일반 업무 전용. - `PULL_REQUEST_TEMPLATE.md`:
검수 항목 강화. - `copilot-instructions.md`: AGENTS.md 연계형.

Skills: - SQL 스킬 및 운영용 DB 관련 체계 제거. - 유지 스킬 15개:
`project-planning`, `git-collaboration`, `project-qa`,
`automation-engineering`, `source-research`, `data-engineering`,
`python-development`, `eda-analysis`, `statistical-analysis`,
`data-visualization`, `business-analysis`, `dashboard-development`,
`documentation`, `career-portfolio`, `learning-coach`. - 5개 상위 폴더로
실제 분류 승인: - `01_project_management/`: project-planning,
git-collaboration, project-qa, automation-engineering -
`02_data_engineering/`: source-research, data-engineering,
python-development - `03_data_analysis/`: eda-analysis,
statistical-analysis, data-visualization, business-analysis -
`04_delivery/`: dashboard-development, documentation, career-portfolio -
`05_learning/`: learning-coach - `skill-index.md`도 같은 분류로 개편.

Workflows: - `validate.yml`: 유지·전면 개정. - `integration.yml`: 삭제
후보. - `bootstrap-org-project.yml`: 유지·안전성 보완. -
`bootstrap-tracking.yml`: 유지·수동 실행 중심 개정. - `snapshot.yml`:
유지·전면 개정. - `publish-starter-v0.1.0.yml`: 비활성 보관. -
`publish-starter-v0.1.1.yml`: 비활성 보관. - 기존 PR 및 Release 증거
보존. - 실제 변경은 전체 구조 명세 및 별도 승인 이후.

## 6.9 ai

9개 항목 모두 개편 승인: - `ai/examples/README.md`: 유지·전면 개정. -
`ai/examples/source-research-web-inventory.md`: 원문 보존. -
`ai/examples/verified-case-template.md`: 유지·보완. -
`ai/prompts/analysis.md`: 유지·전면 개정. -
`ai/review_checklists/analysis.md`: 유지·강화. - `ai/skill-index.md`:
5개 대분류로 전면 개정. - 신규 `ai/prompts/data-preparation.md`. - 신규
`ai/prompts/dashboard.md`. - 신규
`ai/review_checklists/ai-quality-cycle.md`.

AI 전처리·검수 원칙: - 원본 덮어쓰기 금지. - copy() 등으로 사본 처리. -
LLM은 정제 규칙과 코드를 제안하고 승인된 코드만 실행. - 전처리 전후
행·열·결측·중복·값 범위 비교. - Dashboard 수치와 원본·가공 데이터 계산
결과 대조. - 오류 재현→수정→재테스트→명세 대조→최종 검수. - AI가 수행한
부분과 사람의 직접 기여를 구분.

## 6.10 outputs

-   분야 우선 구조로 재배치.
-   `tables/` 유지.
-   `figures/` 유지.
-   `statistics/`는 `tables/`에 통합, 별도 폴더 제거.
-   `reports/` 유지.
-   기존 4개 README를 `outputs/README.md` 하나로 통합.
-   Git에는 선별 추적·검수 후 커밋.
-   분야 폴더 후보: `01_structure`, `02_finance`, `03_employment`,
    `04_innovation`, `05_market`, `99_integration`.
-   분야명은 Notebook/Dashboard와 대조해 최종 확정.

## 6.11 portfolio

6개 항목 모두 승인: - 5명 개인별 폴더 유지. - 공통 템플릿 1개 + 개인별
기록 5개. - 신규 `team/project-showcase.md`. -
Issue·PR·Commit·리뷰·테스트·Notebook·Dashboard 등 증거 연결. - AI 활용
과정 별도 기록. - 개인정보·공개 범위 관리, 공개 가능한 증거만 저장. -
실명·계정 연결은 당사자 동의 후.

------------------------------------------------------------------------

# 7. 루트 파일 11개 --- 사용자 결정 대기

현재 main 루트: `.editorconfig`, `.env.example`, `.gitattributes`,
`.gitignore`, `.python-version`, `AGENTS.md`, `CONTRIBUTING.md`,
`README.md`, `pyproject.toml`, `requirements.in`, `requirements.txt`.

직전 제시한 추천안(아직 미승인): - `.editorconfig`: 유지. -
`.gitattributes`: 유지·보완. - `.python-version`: Python 3.12 유지. PR
#28의 3.13은 실제 환경·CI 검증 후 판단. - `.env.example`: 유지·DB 설정
제거. - `.gitignore`: 전면 개정, Git 데이터 저장 및 새 outputs 구조
반영. - `AGENTS.md`: 전면 개정. - `CONTRIBUTING.md`: 전면 개정. -
`README.md`: 전면 개정. - `pyproject.toml`: 유지·검수 기준 보완. -
`requirements.in`: 유지·SQL 제거. - `requirements.txt`: 전면 재생성·SQL
제거 및 5인 환경 검증.

Work는 이 11개만 기존 체크박스 방식으로 사용자 결정을 받는다. 미선택은
승인으로 해석하지 않는다.

------------------------------------------------------------------------


## 최초 승인 명세 (역사적 원문)

# 통합 구축 및 운영 명세 v3.0 — 초기 구현 기준
2026-12-08 / 5명 / 4주 / Public / 승인: 초기 저장소 환경 구축 요청.
## 범위
KOSIS 기업경영 > 중견기업기본통계 > 중견기업(2015년 이후) 하위 통계표 전체 목록화. 분야별 수집, 목적에 따른 선별 분석. 실제 표명/기간/모집단/업종 기준은 조사 후 확정.
5개 분야 잠정: 기업 구조, 경영·재무, 고용·인재, 투자·혁신, 시장·성장전략. 별도 전담 개발자 없이 모든 구성원이 분석 및 자신의 분석에서 재사용 모듈 1개 이상 개선.
## 확정 의사결정
Q1 공개 유지; Q2 VS Code/Jupyter/GitHub Desktop; Q3 전체 목록화 후 담당 수집·공통 검수.
Q4 분석·DE·AI·자동화·포트폴리오; Q5 4주; Q6 5인 분야별 분석; Q7 데이터 조사 후 질문 협의; Q8 주간+Milestone 검수.
Q9 전체 목록/수집 상태, 분석 선별; Q10 공통+분야 전처리; Q11 단위별 병합; Q12 수동+API 실증; Q13 공개 가능 원본/메타데이터 및 재현; Q14 PostgreSQL.
Q15 적합한 통계만; Q16 ML 제외; Q17 Python 대시보드; Q18 분야별 보고+공동 결론/발표.
Q19 단일 저장소; Q20 단기 Branch+PR; Q21 Issues/Projects/Milestones/Actions/Discussions/Releases; Q22 자유 병합; Q23 자동 설치/venv/버전 검사; Q24 환경/데이터/코드/노트북/통합 검수.
Q25 AI 적극 활용+직접 검수; Q26 각자 AI+공통 지침; Q27 프로젝트 스킬; Q28 AI+사람+동료 리뷰; Q29 환경/데이터/검수/통합/관리 자동화; Q30 개인별 공통 모듈.
Q31 개인 증빙; Q32 분석/Git/리뷰/자동화/발표/교차실행; Q33 코드/보고서/가이드/기여/Release.
Q34 모든 팀원 병합 가능, PR·동료 리뷰·테스트 운영 규칙; Q35 담당 분석에서 재사용 기능; Q36 필수 우선; Q37 로컬+공동 PostgreSQL; Q38 무료 관리형 비교; Q39 DBeaver/Python/SQL; Q40 재현+별도 백업; Q41 5인 환경 조사 후 버전 확정; Q42 Streamlit+Plotly; Q43 무료 배포 후검토; Q44 각자 페이지; Q45 주요 AI 기록; Q46 MIT 기여자 동의 후, 데이터 별도; Q47 PDF+발표+개인 포트폴리오.
## 별도 승인
서버/계정 개설, 지출, API 키, 외부 배포, 팀원 초대 및 개인정보, MIT 동의, 실제 PC 변경, 조직 보안정책 변경, 이력 초기화, 공동 DB 삭제.
## 완료
5인 설치/실행, 전수 목록, 통계 단위 검수, 5개 분석+통합, SQL/DB 복원, 대시보드 6페이지, AI 및 개인별 모듈/리뷰 증빙, 최종 보고서·발표·Release. 실제 검수 상태는 docs/qa.md.

