# Six Member Map — 6인 직무·책임 지도

## 역할과 분석 경로

```mermaid
flowchart TB
    I["공통 프로젝트: 중견기업 경영 분석"]
    I --> M1["01 경영기획 · 기업구조"]
    I --> M2["02 경영관리 · 경영"]
    I --> M3["03 인사 · 고용·인재"]
    I --> M4["04 전략기획 · 투자·혁신"]
    I --> M5["05 마케팅 · 시장·성장"]
    I --> M6["06 재무·회계·총무 · 재무·회계"]
    M1 --> A1["analysis/01_structure"]
    M2 --> A2["analysis/02_management"]
    M3 --> A3["analysis/03_employment"]
    M4 --> A4["analysis/04_innovation"]
    M5 --> A5["analysis/05_market"]
    M6 --> A6["analysis/06_finance"]
    A1 --> X["99 통합 · 승인된 결과만"]
    A2 --> X
    A3 --> X
    A4 --> X
    A5 --> X
    A6 --> X
    X --> D["통합 Dashboard · 보고서 · 발표"]
```

## 운영 책임

| Member | 직무 | 분석 영역 코드 | 담당 Issue — 공식 등록 제목 |
|---|---|---|---|
| 01 | 경영기획 | structure | [[M4] 직무 1 — 경영기획 / 기업구조 분석](https://github.com/susususupersu/sub_study/issues/12) |
| 02 | 경영관리 | management | [[M4] 직무 2 — 경영관리 / 경영 분석](https://github.com/susususupersu/sub_study/issues/13) |
| 03 | 인사 | employment | [[M4] 직무 3 — 인사 / 고용·인재 분석](https://github.com/susususupersu/sub_study/issues/14) |
| 04 | 전략기획 | innovation | [[M4] 직무 4 — 전략기획 / 투자·혁신 분석](https://github.com/susususupersu/sub_study/issues/15) |
| 05 | 마케팅 | market | [[M4] 직무 5 — 마케팅 / 시장·성장 분석](https://github.com/susususupersu/sub_study/issues/16) |
| 06 | 재무·회계·총무 | finance | [[M4] 직무 6 — 재무·회계·총무 / 재무·회계 분석](https://github.com/susususupersu/sub_study/issues/45) |

모든 팀원은 직무 분석과 별도로 공통 모듈·품질·자동화·문서 개선에 기여합니다. 실제 계정과 Issue 담당자는 팀 회의에서 합의하기 전까지 임의 지정하지 않습니다. 표의 Issue 링크는 GitHub에 등록된 공식 제목으로 표시했습니다.

[운영 상세](../guides/six-member-operation.md) · [6인 역할 및 프로젝트 명세](../specification/domain-proposal.md)
