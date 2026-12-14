# 저장소 구조도

> 이 문서는 **코드·데이터·산출물이 어디에 있고 어떻게 연결되는지** 설명합니다. 실제 착수 순서는 [첫날 시작](start-here.md), 상세 사용 절차는 [팀원 통합 사용 설명서](team-manual.md)를 따릅니다.

## 1. 전체 아키텍처

\`\`\`mermaid
flowchart TB
    CFG["config/team.json<br/>6인 직무 · 경로 · 브랜치 기준"]
    SRC["src/<br/>공통 Python 모듈"]
    SCRIPTS["scripts/<br/>설치 · 처리 · 검수 · 백업"]
    TESTS["tests/<br/>회귀 · 권리 · 품질 · UI 검수"]
    ORIG["data/original/<br/>원본 CSV · 로컬 보존"]
    MAP["data/reference/<br/>직무별 YAML 매핑"]
    CAND[".work/candidates/<br/>비공개 후보 CSV + JSON"]
    META["data/metadata/<br/>catalog · dictionary · manifest · registry"]
    APPROVED["data/processed/<br/>승인된 CSV"]
    ANALYSIS["analysis/<br/>6개 직무 + 통합 분석"]
    DASH["dashboard/<br/>통합 1 + 직무별 6"]
    OUTPUTS["outputs/<br/>tables · figures · reports"]
    PORT["portfolio/<br/>개인 6 + 팀 성과"]

    CFG --> ANALYSIS
    ORIG --> MAP --> CAND
    CAND --> META
    META -->|"사람 검수·승인"| APPROVED
    APPROVED --> ANALYSIS
    SRC --> SCRIPTS
    SRC --> ANALYSIS
    SRC --> DASH
    TESTS -. "자동 검수" .-> SRC
    TESTS -.-> ANALYSIS
    ANALYSIS --> DASH
    ANALYSIS --> OUTPUTS
    DASH --> OUTPUTS
    OUTPUTS --> PORT
\`\`\`

## 2. 최상위 폴더 지도

| 경로 | 목적 | 주 사용 주체 |
|---|---|---|
| \`README.md\`, \`AGENTS.md\`, \`CONTRIBUTING.md\` | 프로젝트 진입·AI 규칙·기여 규칙 | 전원 |
| \`.github/\`, \`docs/\`, \`ai/\` | Issue/PR 양식·CI·명세·운영 문서·AI 프롬프트/검수표 | 전원·관리자 |
| \`config/\`, \`.vscode/\`, \`pyproject.toml\`, \`requirements.txt\` | 팀·데이터·환경·도구 설정 | 공통 담당자 |
| \`data/original/\` | 직무별 원본 CSV 보관. 기본적으로 로컬 전용이며 Git 추적 금지 | 표 담당자 |
| \`data/reference/\` | 통계표별 YAML 매핑과 공통 템플릿 | 표 담당자 |
| \`data/metadata/\` | 137개 후보 목록, 정의·권리·최신성 검토, catalog 등 관리 대장 | 전원 |
| \`.work/candidates/\` | 비공개 표준화 후보 CSV+JSON. Git 추적 금지 | 표 담당자 |
| \`data/processed/\` | 권리·검수 승인된 표준 CSV 및 연결 증거 | 담당자·리뷰어 |
| \`src/\` | 설정·팀 계약·수집·표준화·승인 조회·시각화·분류·백업 공통 모듈 | 공통 기여자 |
| \`scripts/\` | 설치·데이터 작업대·후보 생성·검수·백업 실행 도구 | 전원·관리자 |
| \`analysis/\` | 6개 직무 분석, 99 통합 분석, 개인별 작업 공간 | 전원 |
| \`dashboard/\` | Streamlit 통합 홈과 직무별 6개 페이지 | 전원 |
| \`tests/\` | 데이터·권리·해시·병합·환경·팀 계약·Dashboard 회귀 테스트 | 전원 |
| \`outputs/\` | 직무별 및 통합 \`tables/\`, \`figures/\`, \`reports/\` | 전원 |
| \`portfolio/\` | 개인별 기여 증거 6개, 공통 템플릿, 팀 쇼케이스 | 전원 |

## 3. 6개 직무별 코드 경로

| 팀원 | 내부 코드 | 분석 코드 | Dashboard |
|---|---|---|---|
| 01 경영기획 / 기업구조 | \`structure\` | \`analysis/01_structure/\` | \`dashboard/pages/1_structure.py\` |
| 02 경영관리 / 경영 | \`management\` | \`analysis/02_management/\` | \`dashboard/pages/2_management.py\` |
| 03 인사 / 고용·인재 | \`employment\` | \`analysis/03_employment/\` | \`dashboard/pages/3_employment.py\` |
| 04 전략기획 / 투자·혁신 | \`innovation\` | \`analysis/04_innovation/\` | \`dashboard/pages/4_innovation.py\` |
| 05 마케팅 / 시장·성장 | \`market\` | \`analysis/05_market/\` | \`dashboard/pages/5_market.py\` |
| 06 재무·회계·총무 / 재무·회계 | \`finance\` | \`analysis/06_finance/\` | \`dashboard/pages/6_finance.py\` |
| 통합 | \`integration\` | \`analysis/99_integration/\` | \`dashboard/app.py\` |

개인 작업 공간은 \`analysis/members/member_XX/\`와 \`portfolio/member_XX/\`입니다. 실제 계정·담당자는 팀 합의 전까지 비워 둡니다. 직무명, 내부 코드, 경로, Dashboard 페이지, 고정 브랜치명은 \`config/team.json\`을 단일 기준으로 사용합니다.

## 4. 데이터 경로의 의미

- **원본:** \`data/original/\`에 보존하고 직접 수정하지 않습니다.
- **매핑:** 실제 원문 헤더·단위·결측·분류를 확인한 뒤 \`data/reference/\`의 YAML을 작성합니다.
- **후보:** \`.work/candidates/\`에 새 파일명으로 CSV+JSON 증거를 생성합니다.
- **승인:** catalog·권리·해시·manifest 검수 후 승인된 CSV만 \`data/processed/\`에서 사용합니다.
- **분석·전달:** 승인 데이터만 분석·Dashboard·보고서에 연결합니다. 통합 병합은 \`merge_registry.csv\`의 승인 조건을 통과해야 합니다.

137개 통계표는 후보 메타데이터이며 실제 관측값 137건을 의미하지 않습니다. 원본 수집·권리·정의·모집단·단위·최신성 검수와 분석은 담당 팀원이 수행합니다.

## 5. 보존·제외 기준

- 현행 실행 트리에는 Jupyter/Notebook 폴더가 없습니다. 과거 Notebook 원본은 역사적 Git 이력과 검증된 백업에서만 조회합니다.
- SQL/PostgreSQL, 공통 Ollama/로컬 AI는 현행 스터디 환경의 필수 구성에서 제외합니다.
- \`.venv/\`, \`.work/\`, 비공개 원본·후보, 비밀정보, 개인 로그는 공개 Git에 넣지 않습니다.
- [전체 파일 색인](repository-file-index.md)은 현재 추적 파일의 상세 경로 목록입니다.
