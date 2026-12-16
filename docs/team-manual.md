# sub_study 6인 팀 사용 설명서·운영 지침

> GitHub와 Python이 처음인 팀원도 이 문서를 따라 프로젝트 목적, 저장소 구조, 업무 관리, 데이터 분석, 협업, 포트폴리오 작성을 수행할 수 있도록 만든 팀 공통 안내서입니다.
>
> 기준일: 2026-12-16 / 대상: M1~M6 / 작성 브랜치: work/member-01, PR #56 후속 변경분. 아직 main에는 병합되지 않았습니다.

## 0. 처음 읽는 순서

1. [첫 시작 안내](start-here.md) — PC와 Python 준비
2. [6인 역할 안내](guides/six-member-operation.md) — 내 직무·브랜치·분석 폴더 확인
3. 이 문서의 GitHub 기능 설명 — Issue·Milestone·Project·Label·Actions 이해
4. [Git 협업 안내](guides/git-workflow.md) — Commit·Push·PR·Merge
5. [데이터 수집 안내](guides/data-acquisition.md) — KOSIS 표 선택과 원본 보존
6. [코드 읽기 안내](code-reading-guide.md) — src 공통 함수와 import
7. [팀 체크리스트](team-checklists.md) — 실제 작업 순서 확인

### 문서와 규칙의 우선순위

- AGENTS.md는 사용자가 정한 기존 규칙이므로 원문을 변경하거나 축약하지 않습니다.
- config/team.json은 6인 직무·분석 코드·고정 브랜치의 단일 기준입니다.
- GitHub에 실제 등록된 Issue 제목·상태·Label·Milestone은 GitHub의 현재 값을 기준으로 합니다.
- [2026-12-16 CI·테스트 제거 결정](decisions/2026-12-16-ci-tests-removal.md)은 테스트·CI에 대한 최신 추가 결정입니다. AGENTS.md의 과거 테스트 명령은 이 결정 범위에서 현재 실행 지침으로 사용하지 않습니다.
- 날짜가 붙은 과거 검수 기록은 당시의 이력입니다. 현재 사용 방법과 혼동하지 마세요.

## 1. 우리가 만드는 프로젝트

6명이 KOSIS 중견기업 통계를 각자의 회사 직무 관점에서 분석하고, 결과를 서로 비교·통합해 Dashboard, 보고서, 발표자료, 개인·팀 포트폴리오를 만드는 프로젝트입니다.

### 공통 기술 환경

| 구분 | 사용 기술 |
|---|---|
| 코드 편집 | Visual Studio Code |
| 언어 | Python 3.13.8 |
| 데이터 | CSV |
| 협업·버전 관리 | GitHub + GitHub Desktop |
| 화면·시각화 | Streamlit, pandas, matplotlib, Plotly 등 |
| AI | 선택 사항. 무료 AI 또는 AI 미사용으로도 작업 가능 |

현재 스터디 공통 환경에서 제외한 항목은 Jupyter/Notebook, SQL/PostgreSQL, 공통 Ollama·로컬 AI, 초기 ML입니다.

**Python 버전 전환 주의:** 2026-12-16 현재 main은 아직 Python 3.12이고, Python 3.13.8 변경은 PR #56의 work/member-01에 반영되어 있습니다. PR #56이 main에 병합되기 전에는 main이 3.13.8로 전환되었다고 간주하면 안 됩니다.

### 6개 직무

| 멤버 | 직무 | 분석 영역 | 고정 브랜치 | 주 분석 파일 |
|---|---|---|---|---|
| M1 | 경영기획 | 기업구조 | work/member-01 | analysis/01_structure/analysis.py |
| M2 | 경영관리 | 경영 | work/member-02 | analysis/02_management/analysis.py |
| M3 | 인사 | 고용·인재 | work/member-03 | analysis/03_employment/analysis.py |
| M4 | 전략기획 | 투자·혁신 | work/member-04 | analysis/04_innovation/analysis.py |
| M5 | 마케팅 | 시장·성장 | work/member-05 | analysis/05_market/analysis.py |
| M6 | 재무·회계·총무 | 재무·회계 | work/member-06 | analysis/06_finance/analysis.py |

실제 GitHub 계정과 담당자 연결은 팀 합의 전까지 확정하지 않습니다. 현재 config/team.json의 assignee는 모두 비어 있습니다.

## 2. GitHub를 왜 사용하는가?

GitHub는 Python 파일을 저장하는 곳만이 아닙니다. 우리 팀에서는 네 가지를 함께 관리합니다.

1. 코드 보관: 누가 어떤 파일을 언제 수정했는지 기록합니다.
2. 업무 관리: 누가 어떤 분석·수집·문서 작업을 해야 하는지 기록합니다.
3. 협업: 각자 작업한 코드를 확인하고 main에 통합합니다.
4. 성과 증명: Issue·Commit·PR·결과물 링크를 포트폴리오에 연결합니다.

### GitHub 기능 한눈에 보기

| 기능 | 쉬운 뜻 | 우리 프로젝트에서 하는 일 |
|---|---|---|
| Repository | 프로젝트 전체 파일을 보관하는 공간 | sub_study |
| Branch | main과 분리된 개인 작업 공간 | 멤버별 고정 브랜치 |
| Commit | 수정한 내용을 이름 붙여 저장한 기록 | 코드·문서 변경 이력 |
| Push | 내 PC의 Commit을 GitHub에 올리기 | 원격 브랜치에 작업 공유 |
| Fetch / Pull | GitHub의 최신 변경을 가져오기 | 최신 main 반영 |
| Issue | 해야 할 일 한 건을 등록한 업무 티켓 | 분석·데이터·문서 업무 |
| Label | Issue를 구분하는 꼬리표 | 업무 유형·직무·중요도 |
| Milestone | 여러 Issue를 묶은 단계별 목표 | M0~M7 프로젝트 단계 |
| Project | Issue를 모아 보는 업무 현황판 | Organization Project #1 |
| Pull Request | 내 작업을 main에 합쳐 달라는 요청 | 작업 내용 설명·통합 |
| Merge | PR 변경 내용을 대상 브랜치에 합치기 | 작성자가 자기 PR 직접 Merge |
| GitHub Actions | GitHub가 실행하는 자동화 프로그램 | 관리자용 설정 보조 |
| Project Workflow | Project 카드·상태를 자동 관리하는 규칙 | Issue 자동 등록·Status 변경 |
| Ruleset | 브랜치 보호 규칙 | main 삭제·강제 이력 변경 방지 |
| Release | 특정 시점의 결과물을 배포 단위로 표시 | 최종 승인 후 별도 진행 |

**중요:** Project의 Status와 Issue의 Open/Closed는 서로 다른 값입니다. Project에서 In Progress라고 표시되어도 Issue 자체는 Open일 수 있습니다.

## 3. Issue — 실제로 해야 할 일을 등록하는 곳

Issue는 프로젝트의 개별 업무 카드입니다. 분석 질문, 데이터 수집, 코드 수정, 문서 작성, 오류 해결처럼 완료해야 할 일을 하나씩 기록합니다.

### Issue를 찾는 방법

1. GitHub 저장소 sub_study에 접속합니다.
2. 상단 Issues 탭을 누릅니다.
3. 본인에게 지정된 Issue 또는 팀에서 지정한 공식 제목을 찾습니다.
4. Issue 본문에서 목적·작업 범위·완료 기준·관련 자료를 확인합니다.
5. 작업하면서 진행 상황과 중요한 결과를 댓글 또는 연결된 Commit/PR로 남깁니다.

현재 개인 직무 Issue:

| 멤버 | 공식 등록 Issue |
|---|---|
| M1 | [#12 — 직무 1 경영기획 / 기업구조 분석](https://github.com/susususupersu/sub_study/issues/12) |
| M2 | [#13 — 직무 2 경영관리 / 경영 분석](https://github.com/susususupersu/sub_study/issues/13) |
| M3 | [#14 — 직무 3 인사 / 고용·인재 분석](https://github.com/susususupersu/sub_study/issues/14) |
| M4 | [#15 — 직무 4 전략기획 / 투자·혁신 분석](https://github.com/susususupersu/sub_study/issues/15) |
| M5 | [#16 — 직무 5 마케팅 / 시장·성장 분석](https://github.com/susususupersu/sub_study/issues/16) |
| M6 | [#45 — 직무 6 재무·회계·총무 / 재무·회계 분석](https://github.com/susususupersu/sub_study/issues/45) |

공동 업무: [#17 통합 분석](https://github.com/susususupersu/sub_study/issues/17), [#18 Dashboard](https://github.com/susususupersu/sub_study/issues/18), [#19 보고서·발표](https://github.com/susususupersu/sub_study/issues/19), [#20 포트폴리오·최종 검수](https://github.com/susususupersu/sub_study/issues/20).

### Issue 본문 읽는 법

| 항목 | 의미 |
|---|---|
| 목적 | 이 일을 왜 하는가? |
| 담당 직무/담당자 | 어느 분야의 누구 업무인가? |
| 데이터 출처 | 어떤 통계표·파일을 사용하는가? |
| 작업 범위 | 무엇을 어디까지 수행하는가? |
| 완료 기준 | 어떤 결과가 있어야 끝났다고 볼 수 있는가? |
| 장애 및 주의사항 | 진행을 막는 문제나 조심할 점은 무엇인가? |
| Milestone | 어느 프로젝트 단계에 속하는가? |
| 증거 | 결과 파일·Commit·PR·보고서 링크는 무엇인가? |

현재 Issue 템플릿은 일반 업무(task), 분석(analysis), 데이터(data), 오류(bug) 4종입니다. 공통 항목과 유형별 추가 항목이 함께 있습니다. 관련 없는 항목은 해당 없음 또는 미정으로 표시하고, 확인하지 않은 내용을 만들어 쓰지 않습니다.

**제목 규칙 개선 필요:** 기존 Issue 제목은 [M4] 직무 1 — ...처럼 Milestone 단계를 앞에 두지만, 새 Issue 템플릿의 기본 제목은 [analysis], [data] 등 업무 유형을 앞에 둡니다. 두 규칙이 아직 완전히 통일되지 않았습니다. 기존 Issue 공식 제목은 임의로 바꾸지 말고, 신규 Issue는 중복 생성하지 마세요. 제목 컨벤션 통일은 별도 정리 대상으로 남깁니다.

## 4. Label — 업무를 분류하는 꼬리표

현재 저장소에는 총 26개 Label이 있습니다.

| 분류 | 등록된 값 | 용도 |
|---|---|---|
| 업무 유형 8개 | type: task, type: data, type: analysis, type: bug, type: review, type: research, type: docs, type: ai | 어떤 종류의 업무인지 표시 |
| 영역 8개 | area: common, structure, management, employment, innovation, market, finance, integration | 어느 직무·공통 영역인지 표시 |
| 우선순위 4개 | priority: critical, high, normal, low | 중요도 표시 |
| 장애 1개 | blocked | 진행이 막힌 업무 표시 |
| 학습·기록 5개 | STAR, TIL, why - what - how, 부검, 회고 | 학습·성과·실패·회고 기록 |

일반적인 분석 Issue라면 type: analysis + 본인 area + priority: normal처럼 여러 Label을 함께 사용할 수 있습니다. 장애가 생기면 blocked를 추가하고, 해결되면 제거합니다.

Label은 Project의 Area/Priority 필드와 자동으로 완전히 동기화된다고 가정하지 마세요. Issue Label과 Project 필드가 다르면 실제 값을 확인해 관리자에게 정정을 요청합니다.

## 5. Milestone — 프로젝트 단계 관리

Milestone은 여러 Issue를 프로젝트 단계별로 묶습니다. 현재 M0~M7의 8개가 있습니다.

| 단계 | 이름 | 목표 |
|---|---|---|
| M0 | 프로젝트 초기 구축 | 저장소·팀·운영환경 정비 |
| M1 | 공통 실행환경 | 6인 Python·VS Code·Git 실행환경 |
| M2 | 데이터 수집 | 분석에 필요한 KOSIS 표 선택·수동 수집 |
| M3 | 데이터 표준화 | CSV 인코딩·정제·품질 확인 |
| M4 | 직무별 분석 | 6개 직무의 독립 분석 |
| M5 | 종합 분석 | 6개 직무 결과 비교·통합 |
| M6 | 최종 결과물 | Dashboard·보고서·발표 |
| M7 | 최종 검수 | 재현성·포트폴리오·최종 배포 준비 |

현재 연결된 업무는 다음과 같습니다.

- M0: #5, #6
- M1: #7, #8
- M2: #9, #10
- M3: #11
- M4: #12~#16, #45
- M5: #17
- M6: #18, #19
- M7: #20

Milestone은 단계별 업무를 모아 보여줍니다. 날짜가 확정되지 않은 Milestone에 임의 마감일을 입력하지 않습니다.

## 6. Project #1 — 전체 업무 현황판

[Organization Project #1 열기](https://github.com/orgs/susususupersu/projects/1)

Project는 Issue를 한 화면에서 모아 상태·담당자·일정·장애·증거를 확인하는 곳입니다. 마지막으로 확인된 2026-12-14 구성은 업무 카드 19개, View 5개, Status 6개, 사용자 정의 필드 8개, 전체 필드 21개, Project Workflow 7개 중 4개 활성입니다.

### View 5개

| View | 화면 형태 | 사용 목적 |
|---|---|---|
| 전체 업무 | Table | 전체 업무·필드 확인 |
| 진행 보드 | Board | 상태별 카드 이동·진행 확인 |
| 4주 로드맵 | Roadmap | 시작일·목표일 확인 |
| 검수·승인 | Table | Review/Approval 업무 확인 |
| 장애 업무 | Table | blocked 업무 확인 |

### Status 6개

| Status | 의미 |
|---|---|
| Backlog | 아직 시작하지 않음 |
| Ready | 시작 조건이 준비됨 |
| In Progress | 실제 작업 중 |
| Review | 결과 검토 중 |
| Approval | 최종 결정 대기 |
| Done | 업무 완료 |

### 사용자 정의 필드 8개

| 필드 | 의미 |
|---|---|
| Review owner | 결과를 확인할 사람 |
| Priority | High / Normal / Low |
| Area | common / structure / management / employment / innovation / market / finance / integration |
| Start date | 합의한 작업 시작일 |
| Due date | 합의한 목표 완료일 |
| Effort | 예상 작업량. 단위 기준이 미확정이면 임의 입력 금지 |
| Blocker | 작업을 막는 원인 |
| Evidence | 결과 파일·Commit·PR·보고서 링크 |

### 팀원이 카드에서 할 일

1. 본인 Issue가 Project에 있는지 확인합니다.
2. 작업 전 Status를 실제 진행 상태에 맞춥니다.
3. 장애가 생기면 Blocker와 blocked Label을 기록합니다.
4. 일정이 합의되면 Start date와 Due date를 입력합니다.
5. 결과가 생기면 Evidence에 Commit·PR·결과물 링크를 남깁니다.
6. 검토가 필요하면 Review로 옮깁니다.
7. 실제 완료 후 Done으로 바꾸고 Issue 종료 여부를 확인합니다.

Project 구조·필드·View·Workflow를 임의로 추가하거나 삭제하지 않습니다. 상세 화면별 사용법은 [Project 보드 안내](guides/project-board-howto.md)를 따릅니다.

## 7. GitHub Actions와 Project Workflow

둘은 이름이 비슷하지만 실행 대상이 다릅니다.

- GitHub Actions: 코드·스크립트·관리 자동화를 실행합니다.
- Project Workflow: Project 카드의 추가·상태 변경을 자동 처리합니다.

### GitHub Actions — CI 제거 후 유지 검토 대상

현재 PR #56 기준으로 남기는 관리자용 Workflow는 다음 두 개입니다.

| Workflow | 실행 방식 | 역할 |
|---|---|---|
| Initialize issue tracking | 수동 실행 | Milestone·Issue·Label 구성안을 출력하는 미리보기. 원격 항목을 실제 생성하지 않음 |
| Configure organization project (manual) | 수동 실행 | Organization Project 필드·View·항목 설정. 기본은 dry-run, apply는 실제 변경 |

일반 팀원은 두 Workflow를 실행할 필요가 없습니다.

- bootstrap-tracking.yml은 계획을 출력하는 읽기 전용 도구입니다.
- bootstrap-org-project.yml은 기본값이 apply=false입니다. 실제 apply에는 별도 조직 Project 권한 토큰이 필요하며 관리자 승인 없이 실행하지 않습니다.
- validate.yml은 이번 결정으로 제거합니다.
- tests/ 테스트 코드도 제거하고 필요할 때 새 기준으로 재구축합니다.

### Project Workflow — 마지막 확인 기록

2026-12-11 UI에서 확인한 활성 Workflow 이름은 Auto-add to project, Auto-add sub-issues to project, Auto-close issue, Item added to project입니다.

관측된 동작에는 열린 Issue 자동 등록, 새 카드의 Backlog 설정, Issue 종료 시 Done 처리 등이 포함됩니다. 개별 트리거·필터·실행 이력 전체를 최신 시점에 다시 확인한 것은 아니므로 설정 변경 전 관리자 확인이 필요합니다.

## 8. 브랜치와 main 보호 규칙

### 고정 브랜치

- M1: work/member-01
- M2: work/member-02
- M3: work/member-03
- M4: work/member-04
- M5: work/member-05
- M6: work/member-06

각 팀원은 본인 고정 브랜치만 사용합니다. Issue마다 새 브랜치를 만들거나 다른 팀원의 브랜치를 수정하지 않습니다. PR Merge 후에도 고정 브랜치는 삭제하지 않습니다.

### main 보호

2026-12-16 읽기 전용 확인한 Ruleset #29011117의 주요 내용:

- 대상: main
- 삭제 방지
- 강제 이력 변경(non-fast-forward) 방지
- PR 필수
- 필수 승인 리뷰 수 0명
- 필수 CI 상태검사 없음
- 허용 Merge 방식: Merge commit / Squash / Rebase

추가로 require_extra_approval_for_unattributed_changes 조건이 활성화되어 있습니다. 별도 Branch Protection API는 연결 권한 제한으로 조회하지 못했으므로 다른 보호 설정이 전혀 없다고 단정하지 않습니다. PR Merge가 예상과 다르게 차단되면 임의로 우회하지 말고 관리자에게 확인합니다.

**현재 정책:** PR 작성자가 자기 PR을 직접 Merge할 수 있습니다. 동료 검토는 선택적으로 활용하며 필수 Approve 조건으로 두지 않습니다.

## 9. 실제 하루 작업 순서

\`\`\`text
내 Issue 확인
  ↓
본인 work/member-XX 브랜치 선택
  ↓
KOSIS 표와 분석 질문 확인
  ↓
원본 CSV 다운로드·보존
  ↓
실제 수집 표 메타데이터 기록
  ↓
Python 변환·정제·EDA
  ↓
표·그래프·해석·한계 정리
  ↓
Commit → Push
  ↓
main 대상 Pull Request
  ↓
변경 내용과 실행 결과 확인
  ↓
작성자 직접 Merge
  ↓
Issue·Project·Portfolio 갱신
\`\`\`

### GitHub Desktop 기본 순서

1. 저장소를 선택합니다.
2. 본인 브랜치 work/member-XX를 선택합니다.
3. 변경 파일 목록과 Diff를 확인합니다.
4. 필요한 파일만 선택해 Commit합니다.
5. Push origin을 눌러 GitHub에 올립니다.
6. Create Pull Request를 선택합니다.
7. base=main, compare=본인 브랜치인지 확인합니다.
8. PR에 목적·변경 파일·실행 결과·한계를 작성합니다.
9. 작성자가 직접 Merge합니다.
10. Merge 후 Project와 Issue 상태를 갱신합니다.

자세한 절차는 [Git 협업 안내](guides/git-workflow.md)를 따릅니다.

## 10. 저장소 폴더 사용법

| 경로 | 역할 | 사용하는 시점 |
|---|---|---|
| config/ | 팀·프로젝트·데이터 설정 | 공통 설정 확인 |
| scripts/ | 설치·폴더 준비·CSV 변환·실행 도구 | 반복 작업 |
| data/original/ | KOSIS 원본 CSV | 원본 보관 |
| data/metadata/ | 실제 수집 표의 최소 기록 | CSV 수집 후 |
| data/reference/ | 표 구조·필드·필요한 매핑 참고 | 특수 표 처리 |
| data/processed/ | 변환·정제 CSV | 분석 자료 |
| src/ | 공통 Python 함수 | 공통 기능 재사용 |
| analysis/01~06/ | 직무별 분석 코드 | 실제 분석 |
| analysis/99_integration/ | 직무 결과 통합 검토 | 분야 간 비교 |
| analysis/members/member_XX/ | 개인 실험·연습 코드 | 초안·실험 |
| dashboard/ | Streamlit 화면 | 분석 결과 조회 |
| outputs/ | 표·그래프·보고서 | 결과 저장 |
| portfolio/ | 개인·팀 성과 기록 | 기여 증거 정리 |
| docs/ | 사용설명서·규칙·시각 자료 | 사용법 확인 |
| .github/ | Issue/PR 템플릿·Actions·AI 지침 | 협업·관리 기능 |

현재 src에는 사용 중인 공통 모듈과 과거 기능 보존용 모듈이 함께 있습니다. 모든 함수를 무조건 가져다 쓰지 마세요. [코드 읽기·import 안내](code-reading-guide.md)에서 실제 함수와 사용 구분을 확인하고, src 전수 검토가 끝난 뒤 공통 함수 구성을 확정합니다.

### src 공통 함수 가져오기

\`\`\`python
from src.data import load_csv, safe_merge

csv_path = "data/processed/01_structure/company.csv"
frame = load_csv(csv_path)
\`\`\`

from src.data는 src 폴더의 data.py를 대상으로 하고, import load_csv는 그 파일 안의 load_csv 함수만 가져옵니다. 여러 함수를 쉼표로 나열해 함께 가져올 수도 있습니다.

모듈 전체를 별칭으로 가져오는 방법:

\`\`\`python
import src.data as data_tools

frame = data_tools.load_csv("data/processed/01_structure/company.csv")
\`\`\`

함수의 입력값·출력값·주의사항은 [코드 읽기 안내](code-reading-guide.md)를 확인합니다.

## 11. 데이터 수집과 분석 순서

1. 직무 관점에서 분석 질문을 정합니다.
2. KOSIS에서 필요한 통계표를 직접 검색합니다.
3. table_id, 통계표명, 제공기관, 수록기간, 모집단, 단위, 분류, 이용조건을 확인합니다.
4. CSV를 data/original/NN_domain/에 보관합니다.
5. 실제 다운로드한 표만 data/metadata/dataset_register.csv에 기록합니다.
6. 필요한 경우 scripts/convert_csv.py로 UTF-8 변환본을 data/processed/에 새로 만듭니다.
7. 본인 직무 analysis/NN_domain/analysis.py에서 EDA·통계·시각화를 수행합니다.
8. 결과를 outputs/에 저장하고 Dashboard와 포트폴리오에 연결합니다.

원본 CSV는 수정·덮어쓰기하지 않습니다. 원본 파일은 기본적으로 GitHub에 올리지 않습니다. 재배포 권리가 확인되지 않은 정제 데이터도 공개 저장소에 올리지 않습니다.

### 후보 목록 현황 — 인수인계 검증 기록(2026-12-16)

| 자료 | 확인된 상태 |
|---|---|
| 기존 전체 후보 목록 | 137개 |
| 과거 부분 목록 | 81개 |
| 기본 메타데이터 검토 목록 | 11개 |
| 추가 메타데이터 검토 목록 | 126개 |
| 별도 후보 목록 | 117개, 원본 미확보·table_id 대조 대기 |

137개 매핑 초안은 6개 직무별 18·19·19·41·27·13개로 나뉩니다. 이는 분류 초안이지 최종 분석 대상이나 실제 다운로드 완료량이 아닙니다. 81·11·126은 서로 다른 검토 목록이므로 합산하거나 서로 포함된다고 가정하지 않습니다. 117개는 137개와 별도 후보 목록으로 보존하며 원본 확보 전까지 중복·누락·추가 관계를 확정하지 않습니다.

실제 분석에는 분석 질문에 필요한 표만 선택하고, 원본 table_id와 목록의 관계를 확인한 뒤 실제 다운로드한 표만 메타데이터에 기록합니다.

## 12. 포트폴리오 작성

현재 폴더:

- portfolio/template.md: 개인 기록 공통 양식
- portfolio/member_01/README.md ~ member_06/README.md: 개인별 기여 기록
- portfolio/team/project-showcase.md: 팀 전체 성과

개인 기록에는 담당 직무, 문제·분석 질문, KOSIS table_id·출처·기간·모집단·단위, 분석 방법, 실제 결과, 직접 작성·수정한 코드, Issue·Commit·PR 링크, 한계, AI 사용과 검증을 기록합니다.

### 자동 작성 가능성

현재 자동 포트폴리오 생성 프로그램은 아직 없습니다. 구축한다면 다음 순서가 적절합니다.

1. 개인 README에 일정한 항목으로 작업을 기록합니다.
2. Python 프로그램이 GitHub Issue·Commit·PR·변경 파일 링크를 수집합니다.
3. 분석 결과·표·그래프·데이터 출처를 연결합니다.
4. 선택적으로 LLM이 문제→행동→결과→배운 점 형식으로 문장 초안을 만듭니다.
5. 본인이 수치·기여·해석을 검증하고 확정합니다.

GitHub 활동은 자동 수집할 수 있지만 분석 판단 이유, 실제 성과, 배운 점은 사람이 기록해야 합니다. LLM이 기여도나 성과 수치를 만들어서는 안 됩니다.

## 13. AI 사용 원칙

- AI가 만든 코드와 분석을 작성자가 이해하고 설명할 수 있어야 합니다.
- 실제 데이터·개인정보·비밀정보·API 키를 승인 없이 외부 AI에 입력하지 않습니다.
- AI 제안과 직접 작성한 내용을 구분합니다.
- AI가 제시한 수치·해석·출처는 원자료로 확인합니다.
- AI를 사용하지 않았다면 미사용이라고 기록합니다.

## 14. CI·테스트가 없는 현재 운영에서 확인하는 방법

2026-12-16 사용자 결정에 따라 CI 자동 검사와 tests/ 테스트 코드는 제거합니다. 필요해지는 시점에 새로운 기준으로 재구축합니다.

대신 실제 작업 파일을 직접 실행하고 결과를 확인합니다.

| 확인 대상 | 실행·확인 방법 |
|---|---|
| Python 환경 | python scripts/check_environment.py |
| 데이터 폴더 | python scripts/setup_data_workspace.py status |
| 공통 시작 파일 | python scripts/run_all.py --mode starter |
| 직무별 분석 | 본인 analysis/NN_domain/analysis.py 직접 실행 |
| Dashboard | python -m streamlit run dashboard/app.py |
| Git 변경 내용 | GitHub Desktop Diff 또는 git diff --check |

run_all.py --mode starter는 공통 시작 스크립트를 실제 실행하는 도구이며 pytest 기반 테스트 스위트가 아닙니다.

작업 후에는 실행 오류, 원본 보존, 행·열·기간·단위·결측·중복, 결과 표·그래프, Dashboard 수치, 재현 가능성을 확인합니다.

## 15. 초보자가 자주 헷갈리는 용어

| 용어 | 쉬운 뜻 |
|---|---|
| Clone | 저장소를 내 PC로 처음 복사 |
| Fetch | 원격 변경 이력 확인 |
| Pull | 원격 변경 내용을 내 브랜치에 반영 |
| Push | 내 Commit을 GitHub로 올리기 |
| Commit | 변경 내용을 설명과 함께 저장 |
| Branch | main과 분리된 작업 공간 |
| PR | 변경 내용을 main에 합치기 위한 요청 |
| Merge | PR 변경 내용을 합치는 작업 |
| Conflict | 같은 부분을 다르게 수정해 자동 병합할 수 없는 상태 |
| Issue | 해야 할 일 |
| Milestone | 단계별 목표 |
| Project | 전체 업무 현황판 |
| Label | 업무 분류 꼬리표 |
| Workflow | 조건에 따라 실행되는 자동화 규칙 |
| Evidence | 내가 한 일을 증명하는 자료 |
| EDA | 분석 전에 데이터 구조·분포·관계를 살펴보는 과정 |

## 16. 문제가 생기면

1. 파일을 삭제하거나 초기화하지 않습니다.
2. GitHub Desktop에서 현재 브랜치와 변경 파일을 확인합니다.
3. 오류 메시지와 재현 순서를 기록합니다.
4. Issue에 장애 내용을 남기고 blocked Label을 붙입니다.
5. 다른 팀원 브랜치를 직접 수정하지 않습니다.
6. git reset --hard, Force Push, 공유 이력 재작성은 하지 않습니다.
7. 원인 확인이 어려우면 관리자에게 현재 화면과 오류를 공유합니다.

## 17. 세부 문서

- [팀원 첫 시작](start-here.md)
- [팀별 체크리스트](team-checklists.md)
- [6인 역할 및 작업 경로](guides/six-member-operation.md)
- [GitHub Project 보드 사용법](guides/project-board-howto.md)
- [Git 협업 방법](guides/git-workflow.md)
- [관리자 전용 GitHub 설정](guides/github-admin.md)
- [Python 설치 환경](guides/setup.md)
- [데이터 수집](guides/data-acquisition.md)
- [CSV 처리](guides/data-processing.md)
- [코드 읽기와 import](code-reading-guide.md)
- [포트폴리오 작성](guides/portfolio.md)
- [저장소 구조 지도](repository-map.md)
- [과거 QA·검수 이력](qa.md): 역사 기록이며 현재 CI·테스트 실행 지침이 아닙니다.
