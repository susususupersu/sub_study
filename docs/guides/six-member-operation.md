# 6인 직무·책임 및 실제 작업 경로

실제 GitHub 계정·이름·Issue 담당자·Review owner는 팀 회의에서 합의하기 전까지 임의 배정하지 않습니다. config/team.json이 직무명·내부 코드·개인 작업 경로·Dashboard 경로의 단일 기준입니다.

## 1. 6개 직무 구조

| 팀원 슬롯 | 직무 | 분석 영역 | 내부 코드 | 분석 경로 |
|---|---|---|---|---|
| 01 | 경영기획 | 기업구조·기업 현황·규모·유형 | structure | analysis/01_structure/analysis.py |
| 02 | 경영관리 | 경영활동·운영 현황·경영성과 | management | analysis/02_management/analysis.py |
| 03 | 인사 | 고용·인력·인재·조직 구성 | employment | analysis/03_employment/analysis.py |
| 04 | 전략기획 | 투자·혁신·연구개발·신사업 | innovation | analysis/04_innovation/analysis.py |
| 05 | 마케팅 | 시장·성장·시장 진출·경쟁력 | market | analysis/05_market/analysis.py |
| 06 | 재무·회계·총무 | 재무구조·매출·수익성·자산·부채·일반관리 | finance | analysis/06_finance/analysis.py |

## 2. 담당 Issue — 공식 등록 제목

| 팀원 | 담당 Issue |
|---|---|
| 01 | [M4] 직무 1 — 경영기획 / 기업구조 분석 (#12) |
| 02 | [M4] 직무 2 — 경영관리 / 경영 분석 (#13) |
| 03 | [M4] 직무 3 — 인사 / 고용·인재 분석 (#14) |
| 04 | [M4] 직무 4 — 전략기획 / 투자·혁신 분석 (#15) |
| 05 | [M4] 직무 5 — 마케팅 / 시장·성장 분석 (#16) |
| 06 | [M4] 직무 6 — 재무·회계·총무 / 재무·회계 분석 (#45) |

공동 통합 Issue: #17 통합 분석, #18 Dashboard, #19 보고서·발표, #20 포트폴리오·최종 검수.

## 3. 개인 작업 경로와 Dashboard

| 팀원 | 개인 연습·모듈 공간 | Dashboard |
|---|---|---|
| 01 | analysis/members/member_01/ | dashboard/pages/1_structure.py |
| 02 | analysis/members/member_02/ | dashboard/pages/2_management.py |
| 03 | analysis/members/member_03/ | dashboard/pages/3_employment.py |
| 04 | analysis/members/member_04/ | dashboard/pages/4_innovation.py |
| 05 | analysis/members/member_05/ | dashboard/pages/5_market.py |
| 06 | analysis/members/member_06/ | dashboard/pages/6_finance.py |

개인별 기여 증거는 portfolio/member_XX/에 기록합니다.

## 4. 업무 진행 흐름

1. 본인 Issue와 완료 기준 확인
2. 본인 고정 브랜치 선택
3. KOSIS 원문·권리·정의 확인
4. 원본 CSV 보존 및 메타데이터 기록
5. Python 분석 및 시각화
6. 결과와 한계 기록
7. Commit·Push·PR
8. 작성자 직접 Merge
9. Issue·Project·Portfolio 갱신

## 5. 첫날 실행

1. [첫 시작 안내](../start-here.md)에 따라 저장소를 Clone합니다.
2. Windows는 scripts/setup.bat, Linux/macOS는 bash scripts/setup.sh를 실행합니다.
3. 저장소 .venv Python을 선택하고 scripts/check_environment.py를 실행합니다.
4. scripts/setup_data_workspace.py init은 최초 1회, 이후에는 status로 확인합니다.
5. 본인 고정 브랜치 work/member-XX를 선택합니다.
6. 본인 직무 분석 파일에서 작업합니다.
7. 공통 src 변경은 영향 범위를 확인하고 팀과 협의합니다.

## 6. 데이터·Git·AI 원칙

- 원본 CSV는 data/original/에 보존하고 수정·덮어쓰기하지 않습니다.
- 137개와 117개 후보 목록은 원본 대조 전까지 통합하거나 확정하지 않습니다.
- 실제로 수집한 표만 최소 메타데이터에 기록합니다.
- 원본·개인정보·비밀정보를 보호합니다.
- 본인 고정 브랜치를 유지하고 main 직접 Push·Force Push·타인 브랜치 변경을 금지합니다.
- AI는 선택 사항이며 AI 없이도 수행할 수 있어야 합니다.

## 7. 현재 수동 검수

2026-12-16 결정으로 CI와 tests/는 제거합니다. 각 팀원은 변경한 Python 파일을 직접 실행하고 데이터·출력·Dashboard를 확인합니다. 실제 6대 PC 검수와 실제 분석 성과는 단일 PC 확인이나 과거 CI 기록으로 대체할 수 없습니다.

[팀 사용 설명서](../team-manual.md) · [팀 체크리스트](../team-checklists.md) · [Git 워크플로](git-workflow.md)
