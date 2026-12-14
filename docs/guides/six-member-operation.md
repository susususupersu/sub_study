# 6인 직무·책임표

> 이 문서는 **누가 무엇을 담당하는지** 확인하는 역할 안내입니다. 실제 직무·경로·브랜치의 단일 기준은 \`config/team.json\`입니다. 실제 GitHub 계정과 담당자는 팀 회의에서 합의하기 전까지 미배정 상태입니다.

## 1. 6개 직무 구조

\`\`\`mermaid
flowchart TB
    subgraph TEAM["6개 회사 직무"]
      M1["01 경영기획<br/>기업구조"]
      M2["02 경영관리<br/>경영"]
      M3["03 인사<br/>고용·인재"]
      M4["04 전략기획<br/>투자·혁신"]
      M5["05 마케팅<br/>시장·성장"]
      M6["06 재무·회계·총무<br/>재무·회계"]
    end
    M1 --> IN["공통 검수 · 통합"]
    M2 --> IN
    M3 --> IN
    M4 --> IN
    M5 --> IN
    M6 --> IN
    IN --> DASH["통합 Dashboard"]
    IN --> OUT["종합 보고서 · 발표"]
    IN --> PORT["개인 · 팀 포트폴리오"]
\`\`\`

## 2. 담당 업무 및 경로

| 팀원 | 직무 / 분석 범위 | 내부 코드 | 분석 경로 | Dashboard | 담당 Issue |
|---|---|---|---|---|---|
| 01 | 경영기획 / 기업구조·기업 현황·규모·유형 | \`structure\` | \`analysis/01_structure/\` | \`1_structure.py\` | [M4] [직무 1 — 경영기획 / 기업구조 분석](https://github.com/susususupersu/sub_study/issues/12) |
| 02 | 경영관리 / 경영활동·운영 현황·경영성과 | \`management\` | \`analysis/02_management/\` | \`2_management.py\` | [M4] [직무 2 — 경영관리 / 경영 분석](https://github.com/susususupersu/sub_study/issues/13) |
| 03 | 인사 / 고용·인력·인재·조직 구성 | \`employment\` | \`analysis/03_employment/\` | \`3_employment.py\` | [M4] [직무 3 — 인사 / 고용·인재 분석](https://github.com/susususupersu/sub_study/issues/14) |
| 04 | 전략기획 / 투자·혁신·연구개발·신사업 | \`innovation\` | \`analysis/04_innovation/\` | \`4_innovation.py\` | [M4] [직무 4 — 전략기획 / 투자·혁신 분석](https://github.com/susususupersu/sub_study/issues/15) |
| 05 | 마케팅 / 시장·성장·시장 진출·경쟁력 | \`market\` | \`analysis/05_market/\` | \`5_market.py\` | [M4] [직무 5 — 마케팅 / 시장·성장 분석](https://github.com/susususupersu/sub_study/issues/16) |
| 06 | 재무·회계·총무 / 재무구조·매출·수익성·자산·부채 | \`finance\` | \`analysis/06_finance/\` | \`6_finance.py\` | [M4] [직무 6 — 재무·회계·총무 / 재무·회계 분석](https://github.com/susususupersu/sub_study/issues/45) |

Dashboard 파일의 실제 경로는 \`dashboard/pages/\` 아래이며, 위 표는 파일명만 표시합니다. 직무별 후보 표 개수는 승인된 업무량이나 개인 할당량이 아니므로 담당자 배정 기준으로 사용하지 않습니다.

## 3. 공통 통합 업무

- [M5] [6개 직무 결과 통합 및 종합 분석](https://github.com/susususupersu/sub_study/issues/17)
- [M6] [Streamlit 통합 및 6개 직무별 Dashboard](https://github.com/susususupersu/sub_study/issues/18)
- [M6] [통합 보고서 및 6인 발표자료](https://github.com/susususupersu/sub_study/issues/19)
- [M7] [AI·자동화·6인 포트폴리오 및 최종 Release 검수](https://github.com/susususupersu/sub_study/issues/20)

모든 구성원은 독립 분석 질문과 공통 재사용 모듈 기여를 수행합니다. 공통 \`src/\` 또는 데이터 계약을 바꾸는 작업은 별도 Issue와 동료 리뷰로 통합합니다.

## 4. 작업 규칙

- 개인 작업 공간: \`analysis/members/member_XX/\`, \`portfolio/member_XX/\`.
- 고정 브랜치: \`work/member-01\`~\`work/member-06\`. Issue마다 새 브랜치를 만들지 않습니다.
- 한 번에 하나의 Issue를 진행하고, 다른 팀원 1명 이상 리뷰와 CI 통과 후 main에 통합합니다.
- 원본 CSV는 수정하지 않습니다. 권리·정의·단위·모집단·최신성 검수 전 자료는 공개 Git에 올리지 않습니다.
- 공통 AI 설치나 유료 구독은 필수가 아닙니다. AI를 사용하지 않아도 모든 업무를 수행할 수 있어야 합니다.

[첫날 착수 절차](../start-here.md) · [Git 협업 워크플로](git-workflow.md) · [데이터 착수](data-acquisition.md) · [팀원 통합 사용 설명서](../team-manual.md)
