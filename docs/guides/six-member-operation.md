# 6인 직무·책임 및 실제 작업 경로

> 실제 GitHub 계정·이름·Issue 담당자·Review owner는 팀 회의에서 합의하기 전까지 임의 배정하지 않습니다. `config/team.json`이 직무명·내부 코드·개인 작업 경로·Dashboard 경로의 단일 기준입니다.

## 1. 6개 직무 구조

| 팀원 슬롯 | 직무 | 분석 영역 | 내부 코드 | 분석 경로 |
|---|---|---|---|---|
| 01 | 경영기획 | 기업구조·기업 현황·규모·유형 | `structure` | `analysis/01_structure/analysis.py` |
| 02 | 경영관리 | 경영활동·운영 현황·경영성과 | `management` | `analysis/02_management/analysis.py` |
| 03 | 인사 | 고용·인력·인재·조직 구성 | `employment` | `analysis/03_employment/analysis.py` |
| 04 | 전략기획 | 투자·혁신·연구개발·신사업 | `innovation` | `analysis/04_innovation/analysis.py` |
| 05 | 마케팅 | 시장·성장·시장 진출·경쟁력 | `market` | `analysis/05_market/analysis.py` |
| 06 | 재무·회계·총무 | 재무구조·매출·수익성·자산·부채·일반관리 | `finance` | `analysis/06_finance/analysis.py` |

각 팀원은 직무 분석뿐 아니라 공통 모듈·품질·자동화·문서 개선에도 기여합니다. 99 통합 영역은 승인된 직무 결과만 연결합니다.


## 2. 담당 Issue — GitHub 등록 공식 제목

| 팀원 | 담당 Issue (공식 등록 제목) |
|---|---|
| 01 | [[M4] 직무 1 — 경영기획 / 기업구조 분석](https://github.com/susususupersu/sub_study/issues/12) |
| 02 | [[M4] 직무 2 — 경영관리 / 경영 분석](https://github.com/susususupersu/sub_study/issues/13) |
| 03 | [[M4] 직무 3 — 인사 / 고용·인재 분석](https://github.com/susususupersu/sub_study/issues/14) |
| 04 | [[M4] 직무 4 — 전략기획 / 투자·혁신 분석](https://github.com/susususupersu/sub_study/issues/15) |
| 05 | [[M4] 직무 5 — 마케팅 / 시장·성장 분석](https://github.com/susususupersu/sub_study/issues/16) |
| 06 | [[M4] 직무 6 — 재무·회계·총무 / 재무·회계 분석](https://github.com/susususupersu/sub_study/issues/45) |

### 공동 통합 Issue

| 단계 | 공동 업무 (공식 등록 제목) |
|---|---|
| M5 | [[M5] 6개 직무 결과 통합 및 종합 분석](https://github.com/susususupersu/sub_study/issues/17) |
| M6 | [[M6] Streamlit 통합 및 6개 직무별 Dashboard](https://github.com/susususupersu/sub_study/issues/18) |
| M6 | [[M6] 통합 보고서 및 6인 발표자료](https://github.com/susususupersu/sub_study/issues/19) |
| M7 | [[M7] AI·자동화·6인 포트폴리오 및 최종 Release 검수](https://github.com/susususupersu/sub_study/issues/20) |

화면에는 Issue 번호만 단독으로 표시하지 않고 GitHub에 등록된 공식 제목을 사용합니다. 실제 assignee와 리뷰어는 팀 회의에서 합의하기 전까지 임의 지정하지 않습니다.

## 3. 개인 작업 경로와 Dashboard

| 팀원 | 개인 연습·모듈 공간 | Dashboard |
|---|---|---|
| 01 | `analysis/members/member_01/` | `dashboard/pages/1_structure.py` |
| 02 | `analysis/members/member_02/` | `dashboard/pages/2_management.py` |
| 03 | `analysis/members/member_03/` | `dashboard/pages/3_employment.py` |
| 04 | `analysis/members/member_04/` | `dashboard/pages/4_innovation.py` |
| 05 | `analysis/members/member_05/` | `dashboard/pages/5_market.py` |
| 06 | `analysis/members/member_06/` | `dashboard/pages/6_finance.py` |

개인별 기여 증거는 `portfolio/member_XX/`에 기록합니다. 실제 담당자·계정이 배정되면 `config/team.json`의 assignee를 팀 합의에 따라 갱신합니다.

## 4. 업무 진행 흐름

```mermaid
flowchart TD
    A["팀 회의: 계정·직무·Issue·리뷰어 합의"] --> B["본인 고정 브랜치 work/member-XX"]
    B --> C["공식 KOSIS 원문·권리·정의 확인"]
    C --> D["원본 CSV 보존 + YAML 매핑"]
    D --> E["Python 표준화 후보 + SHA256"]
    E --> F{"동료 검수·승인"}
    F -->|보완| D
    F -->|승인| G["직무별 Python 분석"]
    G --> H["PR + 리뷰 + CI"]
    H --> I["통합 Dashboard·보고서·포트폴리오"]
```

## 5. 실제 팀원 첫날 실행

1. [첫날 시작](../start-here.md)을 따라 저장소를 Clone하고 `main`을 Fetch/Pull합니다.
2. Windows는 `scripts/setup.bat`, Linux/macOS는 `bash scripts/setup.sh`를 실행합니다.
3. 저장소 `.venv` Python을 선택하고 환경·Ruff·pytest·Starter 검수를 실행합니다.
4. `python scripts/setup_data_workspace.py init`은 최초 1회, 이후에는 `status`로 확인합니다.
5. 팀 회의에서 확정한 본인 고정 브랜치 `work/member-XX`를 선택합니다. Issue별 새 브랜치나 하위 브랜치를 만들지 않습니다.
6. 본인 직무 Python 스크립트와 개인 작업 공간에서 진행하고, 공통 `src/` 변경은 별도 Issue로 합의합니다.
7. Dashboard 통합 홈과 직무별 화면을 확인합니다. 승인 데이터가 없으면 실제 KPI가 비어 있는 것이 정상입니다.

## 6. 데이터·Git·AI 원칙

- 원본 CSV는 `data/original/`에 보존하고 수정·덮어쓰기하지 않습니다.
- 137개는 통계표 후보 메타데이터이며 실제 관측값 137개가 아닙니다.
- 권리·최신성·모집단·단위·정의·해시 검수와 사람 승인이 끝난 CSV만 분석·Dashboard에 사용합니다.
- `dataset_id=org_id:table_id`와 KOSIS 원본 `table_id`를 혼용하지 않습니다.
- 병합은 `merge_registry.csv`의 승인 조건을 통과한 경우에만 수행합니다.
- 고정 브랜치는 병합 후에도 유지합니다. main 직접 push·force push·타인 브랜치 변경을 금지합니다.
- 무료 AI는 선택 사항이며, 팀원 모두 AI 없이 수행할 수 있어야 합니다. 외부 AI에 미승인 원본·API 키·개인정보를 보내지 않습니다.
- Jupyter/Notebook, SQL/PostgreSQL, 공통 Ollama/로컬 AI는 현재 스터디 실행환경에 포함하지 않습니다.

## 7. 프로젝트 완료 기준

6인 실제 환경 검수, 실제 원본·권리·최신성 검수, 승인 CSV, 직무별 분석과 동료 리뷰, 통합 Dashboard, 보고서·발표, 개인·팀 기여 증거, 백업·복원 검수 및 Release 승인까지 확인해야 합니다. 단일 PC 시뮬레이션과 CI 성공은 실제 팀원 PC·계정·사람의 리뷰를 대체하지 않습니다.

[6인 시각 역할 지도](../visuals/six-member-map.md) · [첫날 시작](../start-here.md) · [Git 워크플로](git-workflow.md) · [데이터 착수](data-acquisition.md)
