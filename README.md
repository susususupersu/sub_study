# sub_study — 6인 중견기업 데이터 분석 프로젝트

6명이 KOSIS 중견기업 통계를 각자의 직무 관점에서 분석하고, 결과를 모아 Dashboard·보고서·발표·포트폴리오를 만드는 프로젝트입니다.

## 팀원이 처음이라면

**먼저 [팀 사용 설명서](docs/team-manual.md)를 읽어주세요.** GitHub의 Issue·Milestone·Project·Label·Actions, 저장소 구조, 데이터 수집, Python 코드 사용, PR·Merge, 포트폴리오까지 실제 사용 순서로 설명합니다.

- [첫 시작 안내](docs/start-here.md)
- [팀원용 체크리스트](docs/team-checklists.md)
- [6인 역할·업무 경로](docs/guides/six-member-operation.md)
- [저장소 구조 지도](docs/repository-map.md)
- [코드 읽기·import 안내](docs/code-reading-guide.md)

## 공통 개발환경

- VS Code + Python **3.13.8**
- CSV + Python
- GitHub + GitHub Desktop
- Streamlit
- AI는 선택 사항이며, 무료 AI 또는 AI 없이도 모든 작업을 수행할 수 있습니다.

Jupyter, SQL/PostgreSQL, 공통 Ollama·로컬 AI, 초기 ML은 사용하지 않습니다.

> **버전 전환 상태(2026-12-16):** main은 아직 Python 3.12이며, PR #56의 work/member-01에 Python 3.13.8 변경이 준비되어 있습니다. PR #56 병합 후 main을 팀 전체 기준으로 사용합니다.

## 6개 직무

| 멤버 | 직무 | 분석 영역 |
|---|---|---|
| M1 | 경영기획 | 기업구조 |
| M2 | 경영관리 | 경영 |
| M3 | 인사 | 고용·인재 |
| M4 | 전략기획 | 투자·혁신 |
| M5 | 마케팅 | 시장·성장 |
| M6 | 재무·회계·총무 | 재무·회계 |

직무·폴더·고정 브랜치의 기준은 config/team.json입니다. 실제 GitHub 계정은 팀 합의 전까지 임의 지정하지 않습니다.

## 데이터 흐름

1. 각자 필요한 KOSIS 통계표를 선택합니다.
2. KOSIS에서 CSV를 직접 내려받아 data/original/에 보관합니다.
3. 실제로 내려받은 표만 data/metadata/dataset_register.csv에 기록합니다.
4. 필요한 경우 scripts/convert_csv.py로 UTF-8 변환본을 만듭니다.
5. Python으로 정제·분석하고 결과를 data/processed/와 outputs/에 저장합니다.
6. Dashboard와 포트폴리오에 결과를 연결합니다.

137개와 117개 후보 목록은 원본 대조 전까지 확정하지 않습니다. 실제 선택·다운로드한 표만 기록합니다. 원본 CSV와 재배포 권리가 확인되지 않은 데이터는 GitHub에 올리지 않습니다.

## GitHub 협업 핵심

- 각자 고정 브랜치 work/member-01~work/member-06만 사용합니다.
- main 직접 Push는 금지하고 PR로 통합합니다.
- 작성자는 자기 PR을 직접 Merge할 수 있습니다.
- 동료 Approve는 필수 조건이 아닙니다.
- 2026-12-16 결정으로 CI와 tests/는 제거하고, 필요할 때 새 기준으로 재구축합니다.
- Force Push, 공유 이력 재작성, 타인 브랜치 변경·삭제는 금지합니다.

자세한 내용은 [팀 사용 설명서](docs/team-manual.md)와 [Git 협업 안내](docs/guides/git-workflow.md)를 따릅니다.
