# sub_study 시각 가이드

이 폴더는 저장소 구조와 실제 데이터 작업 순서를 시각적으로 설명합니다. Mermaid 다이어그램은 GitHub에서 렌더링됩니다.

## 추천 열람 순서

| 순서 | 문서 | 확인할 내용 |
|---:|---|---|
| 1 | [Repository Architecture](repository-architecture.md) | setup·data·src·analysis·outputs가 어떻게 연결되는가 |
| 2 | [Data Lifecycle](data-lifecycle.md) | KOSIS 원본을 어떻게 분석용 CSV로 만드는가 |
| 3 | [Six Member Map](six-member-map.md) | 6인 직무와 각자 작업 위치 |
| 4 | [GitHub Workflow](git-workflow.md) | 본인 브랜치·Commit·PR·직접 Merge |
| 5 | [Dashboard Map](dashboard-map.md) | 통합 홈과 직무별 6개 화면 |
| 6 | [Four-week Roadmap](four-week-roadmap.md) | M0~M7 작업 순서 |

## 현행 기본 흐름

KOSIS 수동 선택·다운로드 → 원본 보존·메타데이터 기록 → 필요한 경우 매핑·CSV 변환 → Python 분석 → 결과·Dashboard → 포트폴리오.

동료 Approve나 CI 성공은 필수 Merge gate가 아닙니다. 실제 Merge 가능 여부는 GitHub Ruleset의 현행 설정을 확인합니다. 137/117 후보 수는 원본 대조 전까지 미확정입니다.
