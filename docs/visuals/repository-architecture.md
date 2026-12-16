# Repository Architecture — 저장소 구조와 실제 사용 흐름

## 1. 폴더 그룹과 연결

```mermaid
flowchart TB
    subgraph SETUP["① 환경 구축·운영"]
      CFG["config/\n6인·프로젝트 설정"]
      SCR["scripts/\n설치·환경검사·폴더준비·CSV변환"]
      DOC["docs/ · AGENTS.md\n사용법·규칙·설명"]
      GH[".github/\nIssue·PR 템플릿·관리자 Actions"]
    end
    subgraph DATA["② 데이터 축적"]
      K["KOSIS 공식 통계표"]
      META["data/metadata/\n실제 수집 표 기록"]
      RAW["data/original/\n원본 CSV · 로컬 보존"]
      REF["data/reference/\n정의·선택적 YAML"]
      PROC["data/processed/\n변환·정제 CSV"]
      K --> META
      K --> RAW
      RAW --> REF
      RAW --> PROC
      META -.출처·기간·단위.-> PROC
    end
    subgraph CODE["③ 공통 코드"]
      SRC["src/\nconfig · console · team · data · analysis · visualization"]
    end
    subgraph WORK["④ 실제 분석"]
      A1["analysis/01~06/\n직무별 Python 분석"]
      A2["analysis/99_integration/\n비교 가능한 결과 통합"]
      PROC --> A1
      SRC --> A1
      A1 --> A2
      SRC --> A2
    end
    subgraph DELIVERY["⑤ 결과 활용"]
      OUT["outputs/\n표·그림·보고서"]
      DASH["dashboard/\n통합 홈 + 직무별 6페이지"]
      PORT["portfolio/\n개인·팀 기여 증거"]
      A1 --> OUT
      A2 --> OUT
      A1 --> DASH
      A2 --> DASH
      OUT --> PORT
      DASH --> PORT
    end
```

## 2. 처음 설치와 실제 분석은 다른 구간

- 환경 구축: scripts/setup.bat → .venv/ 생성 → check_environment.py → setup_data_workspace.py init
- 실제 작업: KOSIS 선택 → data/original/ → data/metadata/ → 필요 시 data/reference/ → data/processed/ → analysis/ → outputs/·dashboard/ → portfolio/
- src/는 공통 함수로 연결되는 코드 패키지입니다.
- analysis/members/member_XX/는 개인 초안·재사용 loader 모듈 공간입니다. 기본 starter 실행에는 포함하지 않습니다.

## 3. 핵심 Python import 연결

```mermaid
flowchart LR
  F["analysis/01_structure/analysis.py"] -->|"from src.data import load_csv"| D["src/data.py"]
  F -->|"from src.analysis import preview_domain"| A["src/analysis.py"]
  A -->|"from src.config import ROOT"| C["src/config.py"]
  A -->|"from src.team import load_team_config"| T["src/team.py"]
  M["analysis/members/member_01/data_loader.py"] -->|"from src.data import load_csv"| D
  OTHER["다른 팀원 분석 코드"] -->|"from analysis.members.member_01.data_loader import M1_..."| M
```

analysis/members/member_01/data_loader.py는 실제 표를 선정한 후 만들 파일입니다. 현재는 import 구조를 이해하기 위한 예시입니다.

## 4. 실행 진입점

| 명령·파일 | 언제 | 하는 일 |
|---|---|---|
| scripts/setup.bat | PC 최초 설치 | Python 3.13.8 가상환경과 패키지 설치 |
| scripts/check_environment.py | 설치 후 | Python·필수 패키지 검사 |
| scripts/setup_data_workspace.py init | 데이터 작업 시작 전 | 직무별 폴더·빈 수집 목록 준비 |
| scripts/convert_csv.py | CSV 인코딩이 필요할 때 | 원본을 읽고 processed에 UTF-8 새 파일 생성 |
| scripts/run_all.py --mode starter | 환경/진입점 점검 | 공통 9개 스크립트 실행, 개인 초안 제외 |
| analysis/NN_domain/analysis.py | 일상 분석 | 담당 직무 EDA·통계 코드 |
| dashboard/app.py | 결과 공유 | Streamlit 통합 홈·직무 페이지 |

## 5. 보존 경계

- data/original/ 원본 CSV는 수정·덮어쓰기하지 않습니다.
- 재배포 권리를 확인하기 전 원본을 GitHub에 올리지 않습니다.
- data/processed/는 재현 가능한 코드와 함께 관리하고 권리 확인 후에만 공유합니다.
- src/의 과거 승인·자동수집·백업 모듈은 현재 기본 흐름에서 사용하지 않습니다.
- 2026-12-16 결정으로 CI와 tests/는 제거했습니다. 현재는 변경한 파일을 직접 실행하고 결과를 확인합니다. GitHub Actions의 관리자용 수동 도구와 Project Workflow는 별도 기능입니다.
