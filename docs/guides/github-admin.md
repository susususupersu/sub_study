# GitHub 관리자 설정 안내

이 문서는 관리자 참고용입니다. 팀원이 사용하는 방법은 [단일 팀 사용 가이드](../team-guide.html)를 기준으로 합니다.

## 1. main Ruleset
2026-12-16 읽기 전용 확인 기록:
- 이름: Protect main from deletion and force pushes
- ID: 29011117
- 대상: refs/heads/main
- 상태: active
- main 삭제 방지, non-fast-forward 방지, PR 필수
- required approving review count = 0
- 필수 status check 없음
- Merge 방식: merge / squash / rebase 허용
- 추가 조건 require_extra_approval_for_unattributed_changes 활성
- Branch Protection API는 연결 권한 제한으로 403을 반환했으므로 별도 설정 상세는 미확인.
이번 작업에서 Ruleset·Branch Protection을 변경하지 않았습니다.

## 2. 팀 협업 정책
- 본인 고정 브랜치 work/member-01~06 사용
- main 직접 Push 금지
- PR 작성자는 자기 PR 직접 Merge 가능
- 동료 리뷰는 선택 사항, 필수 Approve 아님
- Force Push·공유 이력 재작성·타인 브랜치 삭제 금지

## 3. Project #1 목표 구성
| 구분 | 목표 |
|---|---|
| Status | Backlog / In Progress / Done |
| View | 전체 업무 / 진척도 보드 / 단계별 로드맵 |
| Milestone | M0~M7 기간 없는 대분류, Due date 없음 |
| 사용자 정의 필드 8개 | Member / Priority / Area / Work type / KOSIS table ID / Data path / Output link / Note |
| 제외 | 검수·승인 View, 장애 업무 View, Start/Due date, Effort, Blocker, Review owner, Evidence |

기본 GitHub 필드 Status·Assignees·Milestone·Labels는 별도로 활용합니다. 단계별 로드맵은 Board 형태로 Milestone 기준 그룹, 진척도 보드는 Status 기준 그룹으로 구성합니다.

**실제 UI 적용 상태:** 이번 작업은 저장소 문서와 설정 스크립트만 새 기준으로 변경했습니다. Organization Project #1의 실제 View·Status·Field·Milestone은 수정하지 않았습니다. 현재 UI는 이전 5개 View·6개 Status·8개 사용자 정의 필드 구성이 남아 있을 수 있습니다. UI 적용 후 실제 화면에서 확인해야 합니다.

## 4. Project 자동화
마지막 실사 기록에서 확인한 활성 Project Workflow 4개는 Auto-add to project, Auto-add sub-issues to project, Auto-close issue, Item added to project입니다. 이번 작업에서 이 자동화는 변경하지 않았습니다.

## 5. GitHub Actions
- bootstrap-tracking.yml: Milestone·Issue·Label 구성안 미리보기, 읽기 전용
- bootstrap-org-project.yml: 새 Project 구성 또는 읽기 전용 확인을 위한 관리자 Workflow
- validate.yml은 CI 제거 결정에 따라 작업 브랜치에서 삭제
- tests/, 테스트 전용 pyproject.toml 제거
- Project bootstrap 스크립트는 기존 Review owner/Start date/Due date/Effort/Blocker/Evidence 필드나 과거 View가 감지되면 기존 데이터를 삭제·변경하지 않고 중단하도록 보호함

## 6. 기존 Project #1 수동 전환 절차

현재 연결된 저장소 도구로는 Organization Project v2의 실제 필드·View를 변경할 수 없습니다. 다음은 UI 적용 시 사용할 순서입니다.

1. 현재 카드와 필드 값 내보내기 또는 기록.
2. Ready·Review·Approval 상태의 각 카드를 실제 상황에 따라 Backlog / In Progress / Done으로 이동.
3. 전체 업무는 유지하고 진행 보드를 진척도 보드로 정리, 4주 로드맵·검수·승인·장애 업무 View는 새 View 3개에 맞춰 정리.
4. Priority·Area는 유지.
5. Review owner·Start date·Due date·Effort는 사용 중단. 기존 값이 있으면 보존 기록 후 삭제.
6. Member·Work type·KOSIS table ID·Data path 생성.
7. Blocker→Note, Evidence→Output link로 이름 변경을 우선 검토하고 기존 값을 보존.
8. Milestone M0~M7 이름·설명을 대분류 기준으로 정리하고 due date는 공란으로 유지.
9. Project Workflow 4개 활성 자동화는 변경하지 않음.

