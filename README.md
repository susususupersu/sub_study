# sub_study — 6인 중견기업 데이터 분석 프로젝트

6명이 KOSIS 중견기업 통계를 각자의 직무 관점에서 분석하고, 비교·통합해 Dashboard·보고서·발표·개인·팀 포트폴리오를 만드는 프로젝트입니다.

## 팀원이 처음이라면

**[sub_study 팀 사용 가이드 열기](docs/team-guide.html)**

GitHub 기능, Issue·Milestone·Project, 저장소 구조, KOSIS CSV 작업, Python·import, 6개 직무, PR·Merge, 포트폴리오와 체크리스트를 한 HTML에 통합했습니다.

## 공통 개발환경

- VS Code + Python **3.13.8**
- CSV + Python
- GitHub + GitHub Desktop
- Streamlit
- AI는 선택 사항이며 AI 없이도 모든 업무를 수행할 수 있습니다.

Jupyter, SQL/PostgreSQL, 공통 Ollama·로컬 AI, 초기 ML은 공통 환경에서 제외합니다.

> **버전 전환 상태:** Python 3.13.8 변경은 PR #56의 작업 브랜치에 반영되어 있습니다. main은 PR 병합 후 팀 전체 기준으로 사용합니다.

## 6개 직무

| 멤버 | 직무 | 분석 영역 |
|---|---|---|
| M1 | 경영기획 | 기업구조 |
| M2 | 경영관리 | 경영 |
| M3 | 인사 | 고용·인재 |
| M4 | 전략기획 | 투자·혁신 |
| M5 | 마케팅 | 시장·성장 |
| M6 | 재무·회계·총무 | 재무·회계 |

직무·폴더·고정 브랜치의 단일 기준은 `config/team.json`입니다. 실제 GitHub 계정은 팀 합의 전까지 임의 지정하지 않습니다.

## 데이터·협업 원칙

- 필요한 KOSIS 표를 팀원이 직접 선택·다운로드합니다.
- 실제 수집한 표만 `data/metadata/dataset_register.csv`에 기록합니다.
- 원본 CSV는 보존하고 변환본은 별도 저장합니다.
- 각자 `work/member-01`~`work/member-06` 고정 브랜치에서 작업합니다.
- main 직접 Push는 금지하고 PR을 사용합니다. 작성자는 자기 PR을 직접 Merge할 수 있습니다.
- 프로젝트 진척은 기간이 아닌 M0~M7 대분류와 Backlog / In Progress / Done으로 관리합니다.
- 2026-12-16 결정으로 CI와 tests/는 현재 운영에서 제외합니다.

