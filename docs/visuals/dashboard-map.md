# Dashboard Map — 실제 통합 홈 1개 + 직무별 6개 화면

현재 Dashboard는 승인·카탈로그 관리 시스템이 아니라 **정제 CSV를 확인하는 간단한 분석 조회 화면**입니다.

## 실제 화면 연결

~~~mermaid
flowchart TB
    APP["dashboard/app.py\\n통합 홈"]
    APP --> SUM["workspace_summary()\\n팀원 수·원본 CSV 수·정제 CSV 수"]
    APP --> P1["1_structure.py"]
    APP --> P2["2_management.py"]
    APP --> P3["3_employment.py"]
    APP --> P4["4_innovation.py"]
    APP --> P5["5_market.py"]
    APP --> P6["6_finance.py"]
    P1 --> COMMON["dashboard/components/common.py\\ndomain_page(title, domain)"]
    P2 --> COMMON
    P3 --> COMMON
    P4 --> COMMON
    P5 --> COMMON
    P6 --> COMMON
    COMMON --> TEAM["src.team.member_for_domain()"]
    COMMON --> FILES["data/processed/NN_domain/*.csv"]
    FILES --> LOAD["src.data.load_csv()"]
    LOAD --> TABLE["행·열 수 + 데이터 미리보기"]
    LOAD --> STATS["숫자 열 기초 통계"]
    LOAD --> CHART["year 열이 있으면 간단한 선 그래프"]
~~~

## 통합 홈

- 팀원 수: `config/team.json`의 6명
- 원본 CSV 수: `data/original/` 아래 CSV 파일 수
- 정제 CSV 수: `data/processed/` 아래 CSV 파일 수
- 직무별 6개 페이지로 이동
- 정제 CSV가 없으면 데이터를 준비하라는 안내 문구 표시

## 직무별 페이지

| 페이지 | 파일 | 읽는 폴더 |
|---|---|---|
| 경영기획·기업구조 | `dashboard/pages/1_structure.py` | `data/processed/01_structure/` |
| 경영관리·경영 | `dashboard/pages/2_management.py` | `data/processed/02_management/` |
| 인사·고용·인재 | `dashboard/pages/3_employment.py` | `data/processed/03_employment/` |
| 전략기획·투자·혁신 | `dashboard/pages/4_innovation.py` | `data/processed/04_innovation/` |
| 마케팅·시장·성장 | `dashboard/pages/5_market.py` | `data/processed/05_market/` |
| 재무·회계·총무 | `dashboard/pages/6_finance.py` | `data/processed/06_finance/` |

각 직무 화면은 CSV 선택, 행·열 수, 데이터 미리보기, 숫자 열 기초 통계를 표시합니다. `year` 열과 숫자 열이 있으면 간단한 선 그래프를 표시합니다.

## 현재 한계

- 원본 KOSIS 검색·자동 다운로드 기능은 없습니다.
- 통계표 후보·담당자 승인·manifest·merge registry를 관리하지 않습니다.
- 실제 통계적 의미, 모집단, 단위, 분류, 결측의 적절성을 자동 판단하지 않습니다.
- 통합 화면의 CSV 개수는 데이터 품질이나 분석 완료를 의미하지 않습니다.
- 정제 CSV가 없으면 빈 상태가 표시되는 것이 정상입니다.

실행: `.\\.venv\\Scripts\\python.exe -m streamlit run dashboard/app.py`
