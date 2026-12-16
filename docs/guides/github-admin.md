# GitHub 관리자 설정 안내

이 문서는 저장소 관리자용입니다. 팀원은 Project 카드와 Issue를 사용하되 Ruleset·Workflow·Project 구조를 임의로 바꾸지 않습니다.

## 1. main Ruleset

2026-12-16 읽기 전용으로 확인한 Ruleset:

- 이름: Protect main from deletion and force pushes
- ID: 29011117
- 대상: refs/heads/main
- 상태: active
- main 삭제 방지
- non-fast-forward 방지
- PR 필수
- required approving review count = 0
- 필수 status check 없음
- 허용 Merge 방식: merge / squash / rebase

추가 조건 require_extra_approval_for_unattributed_changes가 활성화되어 있습니다. Branch Protection API는 연결 권한 제한으로 403을 반환했으므로 별도 Branch Protection 상세 상태는 확인하지 못했습니다. 실제 Merge가 차단되면 관리자 UI에서 원인을 확인하고 임의 우회하지 않습니다.

브랜치 설정은 이번 작업에서 변경하지 않았습니다.

## 2. 작성자 직접 Merge 정책

- PR 작성자는 자기 PR을 직접 Merge할 수 있습니다.
- 동료 Approve는 필수 조건이 아닙니다.
- 동료 검토는 품질 향상을 위한 선택 절차입니다.
- main 직접 Push는 금지합니다.
- 고정 브랜치 work/member-01~06은 Merge 후에도 유지합니다.

## 3. GitHub Actions

2026-12-16 CI 제거 결정 이후 PR 브랜치에서 유지하는 관리자용 Workflow:

| Workflow 파일 | 역할 | 실행 주의 |
|---|---|---|
| bootstrap-tracking.yml | Issue·Milestone·Label 구성안 미리보기 | 읽기 전용 출력. 원격 항목을 생성하지 않음 |
| bootstrap-org-project.yml | Organization Project 설정 | 기본 dry-run. apply는 실제 Project 변경 |

두 Workflow는 workflow_dispatch 수동 실행이며 main에서만 동작하도록 제한되어 있습니다.

bootstrap-org-project.yml은 apply=true와 별도 SUB_STUDY_PROJECT_TOKEN이 있어야 실제 변경합니다. 조직 Project 변경은 별도 승인 후 관리자만 실행합니다.

validate.yml은 CI 제거 결정에 따라 삭제합니다. snapshot.yml은 PR #56에서 이미 제외된 상태입니다. main은 PR #56 병합 전까지 과거 파일을 유지할 수 있습니다.

## 4. Project Workflow와 Actions 구분

Project Workflow는 Project 카드·Status를 자동 관리합니다. GitHub Actions는 코드나 스크립트를 실행합니다. 두 기능을 같은 것으로 취급하지 않습니다.

Project #1은 마지막 확인 기록 기준 View 5개, Status 6개, 사용자 정의 필드 8개, Workflow 7개 중 4개 활성입니다. 세부 조건 변경 전 실제 UI를 확인합니다.

## 5. 관리자 변경 원칙

- Issue·Milestone·Label·Project·Ruleset·계정 권한은 변경 전 대상과 영향 범위를 확인합니다.
- Project Workflow와 Actions는 기본 설정을 보존합니다.
- 조직 Project apply, 권한·계정 변경, Release·외부 공개는 별도 승인 대상으로 둡니다.
- 기존 Git 이력과 6개 고정 브랜치를 보존합니다.
