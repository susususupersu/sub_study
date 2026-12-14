# sub_study — 6인 중견기업 분석 프로젝트

6명이 KOSIS 중견기업 기본통계를 직무별로 조사·분석하고, 검수된 결과를 통합해 Dashboard·보고서·발표·포트폴리오를 완성하는 4주 공동 프로젝트입니다.

- **현재 기반:** VS Code + Python 3.12(기본) / 3.13(지원) + CSV + GitHub + Streamlit
- **데이터 상태:** KOSIS 통계표 137개는 조사 후보 메타데이터입니다. 실제 관측값 수집·권리 검수·분석 승인은 아직 완료되지 않았습니다.
- **현행 제외:** Jupyter/Notebook, SQL/PostgreSQL, 공통 Ollama·로컬 AI, 초기 ML
- **AI 사용:** 무료 AI는 선택 사항이며, AI 없이도 전 과정을 수행할 수 있습니다. 관리자 개인 로컬 AI는 별도 프로젝트입니다.

## 가장 먼저 열 파일

| 누구 | 첫 파일 | 다음 문서 |
|---|---|---|
| 신규 팀원 | [팀원 통합 착수 가이드](docs/team-onboarding.md) | [첫날 시작](docs/start-here.md) · [팀원 통합 사용 설명서](docs/team-manual.md) |
| 직무 담당자 | [6인 직무·책임표](docs/guides/six-member-operation.md) | [데이터 착수 가이드](docs/guides/data-acquisition.md) |
| 코드 구조 확인 | [저장소 구조도](docs/repository-map.md) | [코드 읽기 가이드](docs/code-reading-guide.md) |
| Git 작업 | [Git 협업 워크플로](docs/guides/git-workflow.md) | [기여 규칙](CONTRIBUTING.md) |
| 관리자 | [GitHub 관리자 가이드](docs/guides/github-admin.md) | [Project 현황](docs/guides/project-board.md) |
| AI 에이전트 | [AGENTS.md](AGENTS.md) | [AI 활용 가이드](docs/guides/ai.md) |

## 팀원이 실제로 진행하는 순서

```mermaid
flowchart LR
    A["README"] --> B["첫날 시작"]
    B --> C["Clone · 설치"]
    C --> D["환경 · 테스트 검수"]
    D --> E["담당 직무 · Issue 확인"]
    E --> F["work/member-XX"]
    F --> G["분석 · 테스트"]
    G --> H["PR · 동료 리뷰 · CI"]
    H --> I["승인된 main"]
```

## 프로젝트 구조 한눈에 보기

- `config/`: 직무·경로·환경의 기준 설정
- `data/`: 원본·메타데이터·매핑·승인 CSV
- `src/`, `scripts/`, `tests/`: 공통 Python 모듈·실행·자동 검수
- `analysis/`: 6개 직무별 분석과 통합 분석
- `dashboard/`, `outputs/`, `portfolio/`: 시각화·결과물·기여 증거
- `docs/`, `ai/`, `.github/`: 운영 문서·AI 지침·협업 자동화

자세한 경로는 [저장소 구조도](docs/repository-map.md), 실제 파일 전체 목록은 [저장소 파일 색인](docs/repository-file-index.md)을 확인하세요.

## 공통 안전 원칙

1. 원본 CSV는 수정하지 않고 로컬에서 보호합니다.
2. 권리·정의·모집단·단위·최신성 검수 전 데이터는 공개 저장소에 올리지 않습니다.
3. 승인된 CSV만 분석·Dashboard·통합 결과에 사용합니다.
4. 137개 후보 목록을 실제 관측값이나 분석 완료 실적으로 표현하지 않습니다.
5. 개인 고정 브랜치 `work/member-01`~`work/member-06`에서 작업하고, main은 PR·동료 리뷰·CI를 거쳐 통합합니다.

## 시각 자료로 빠르게 이해하기

[시각 가이드 전체](docs/visuals/README.md)에서 저장소 구조, 6인 역할, 데이터 수명주기, GitHub 협업, Dashboard, 4주 로드맵 및 품질 게이트를 Mermaid 다이어그램으로 확인할 수 있습니다.

## 주요 참고 문서

[4주 업무 계획](docs/workplan.md) · [데이터 규격](docs/specification/data.md) · [프로젝트 명세](docs/specification/project.md) · [검수 대장](docs/qa.md) · [백업·복원](docs/guides/backup-restore.md) · [역사 기록 색인](docs/decisions/archive/README.md)
