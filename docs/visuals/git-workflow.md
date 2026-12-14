# GitHub Workflow — 6인 고정 브랜치 협업

## 실제 협업 흐름

```mermaid
flowchart TD
    A["main · 보호 브랜치"] --> B["담당 Issue·완료 기준 합의"]
    B --> C["본인 work/member-XX 고정 브랜치"]
    C --> D["Fetch/Pull · 최신 main 반영"]
    D --> E["Python·CSV·문서 작업"]
    E --> F["Ruff · pytest · Starter · diff"]
    F --> G["본인 고정 브랜치 Push"]
    G --> H["PR: base main"]
    H --> I["동료 리뷰 1명 이상"]
    I --> J["CI 4개 통과"]
    J --> K{"관리자 병합 승인"}
    K -->|보완| E
    K -->|승인| L["main 통합"]
    L --> M["고정 브랜치 유지 · 최신 main 반영"]
    M --> B
```

## 6인 고정 브랜치

| 팀원 슬롯 | 원격 브랜치 |
|---|---|
| 01 | work/member-01 |
| 02 | work/member-02 |
| 03 | work/member-03 |
| 04 | work/member-04 |
| 05 | work/member-05 |
| 06 | work/member-06 |

Issue별 신규 브랜치·하위 브랜치를 만들지 않습니다. 본인 브랜치만 push하고 병합 후에도 삭제하지 않습니다.

## PR 필수 확인

- base=main, compare=본인 work/member-XX
- 연결 Issue는 제목으로 확인하고 본문에는 Refs #번호 사용
- 변경 파일·범위·테스트 명령·실제 결과·한계·복구 방법 기재
- 다른 팀원 1명 이상의 승인
- CI 4개 통과: Ubuntu/Windows × Python 3.12/3.13
- 승인 권한자가 병합; CI는 동료 리뷰를 대체하지 않음

## 금지

main 직접 push, force push, 공유 이력 재작성, 타인 브랜치 삭제, 원본·비밀·권리 미확정 데이터 공개를 금지합니다. 원격 복구 브랜치의 존재 여부는 실시간 branch 목록으로 확인하며, 과거 문서만으로 현재 존재한다고 단정하지 않습니다.

[상세 절차](../guides/git-workflow.md) · [첫날 시작](../start-here.md)
