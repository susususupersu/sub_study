# sub_study 시각 가이드

이 문서는 팀원이 저장소와 실제 업무를 그림으로 빠르게 이해하도록 만든 Mermaid 다이어그램 모음입니다. GitHub에서 파일을 열면 다이어그램을 렌더링해 볼 수 있습니다. 다이어그램은 사용 설명을 돕는 자료이며, 실제 설정·승인 상태는 각 기준 문서와 GitHub 화면을 확인합니다.

## 추천 열람 순서

| 순서 | 자료 | 답하는 질문 |
|---:|---|---|
| 1 | [Repository Architecture](repository-architecture.md) | 파일·폴더·모듈이 어떻게 연결되는가? |
| 2 | [Six Member Map](six-member-map.md) | 6명이 각각 무엇을 담당하는가? |
| 3 | [Data Lifecycle](data-lifecycle.md) | KOSIS 원문이 분석 데이터가 되려면 무엇을 거치는가? |
| 4 | [GitHub Workflow](git-workflow.md) | 어떤 브랜치에서 어떻게 협업하는가? |
| 5 | [Dashboard Map](dashboard-map.md) | 통합 홈과 6개 직무 화면은 어떻게 나뉘는가? |
| 6 | [Four-week Roadmap](four-week-roadmap.md) | 4주 동안 무엇을 어떤 순서로 진행하는가? |
| 7 | [Quality Gates](quality-gates.md) | 무엇을 검수해야 다음 단계로 넘어갈 수 있는가? |

## 전체 프로젝트 흐름

```mermaid
flowchart TD
    A["6인 직무별 질문·Issue"] --> B["공식 KOSIS 원문·권리 조사"]
    B --> C["원본 CSV + YAML 매핑"]
    C --> D["Python 표준화·품질검수"]
    D --> E{"사람 승인"}
    E -->|대기/반려| C
    E -->|승인| F["직무별 Python 분석"]
    F --> G["통합 1 + 직무별 6 Dashboard"]
    G --> H["보고서·발표·포트폴리오"]
    H --> I["동료 리뷰·CI·최종 승인"]
```

## 문서 우선순위

1. `AGENTS.md` 및 프로젝트·데이터 명세
2. 해당 GitHub Issue와 최신 결정 기록
3. [팀원 통합 사용 설명서](../team-manual.md), [첫날 시작](../start-here.md), [Git 협업](../guides/git-workflow.md)
4. 이 시각 가이드

실제 설정과 다이어그램이 다르면 실제 검수된 설정과 기준 문서를 우선하고, 다이어그램 수정 Issue를 등록합니다.
