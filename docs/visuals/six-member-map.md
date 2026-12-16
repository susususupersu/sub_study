# Six Member Map — 6인 직무·작업 위치 지도

## 역할과 실제 코드 연결

~~~mermaid
flowchart TB
    PROJECT["sub_study\\n중견기업 데이터 분석"]
    PROJECT --> M1["M1 경영기획 · 기업구조"]
    PROJECT --> M2["M2 경영관리 · 경영"]
    PROJECT --> M3["M3 인사 · 고용·인재"]
    PROJECT --> M4["M4 전략기획 · 투자·혁신"]
    PROJECT --> M5["M5 마케팅 · 시장·성장"]
    PROJECT --> M6["M6 재무·회계·총무 · 재무·회계"]
    M1 --> A1["analysis/01_structure"]
    M2 --> A2["analysis/02_management"]
    M3 --> A3["analysis/03_employment"]
    M4 --> A4["analysis/04_innovation"]
    M5 --> A5["analysis/05_market"]
    M6 --> A6["analysis/06_finance"]
    A1 --> IN["99_integration\\n비교 가능성 확인"]
    A2 --> IN
    A3 --> IN
    A4 --> IN
    A5 --> IN
    A6 --> IN
    IN --> RESULT["outputs/99_integration\\nDashboard · 보고서 · 발표"]
~~~

## 역할과 고정 브랜치

| Member | 직무 | 분석 영역 | 분석 경로 | 브랜치 |
|---|---|---|---|---|
| 01 | 경영기획 | 기업구조 | `analysis/01_structure/` | `work/member-01` |
| 02 | 경영관리 | 경영 | `analysis/02_management/` | `work/member-02` |
| 03 | 인사 | 고용·인재 | `analysis/03_employment/` | `work/member-03` |
| 04 | 전략기획 | 투자·혁신 | `analysis/04_innovation/` | `work/member-04` |
| 05 | 마케팅 | 시장·성장 | `analysis/05_market/` | `work/member-05` |
| 06 | 재무·회계·총무 | 재무·회계 | `analysis/06_finance/` | `work/member-06` |

직무 코드와 작업 경로의 기준은 `config/team.json`입니다. 실제 GitHub 계정은 팀 합의 전까지 임의로 지정하지 않습니다.

각 담당자는 자신의 분석 코드·결과물·포트폴리오를 작성합니다. 통합은 무조건 병합하는 절차가 아니라 모집단·기간·분류·단위·분모·결합키가 맞는 자료만 비교하는 분석 단계입니다.

담당 Issue의 공식 제목은 GitHub에서 확인하고, 숫자만으로 업무를 찾기보다 등록된 제목을 사용합니다.
