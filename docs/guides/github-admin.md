# GitHub 관리자·Merge 정책

## 자동화 구성
- `.github/workflows/validate.yml`: 유일한 자동 CI. PR과 main Push에서 Windows + Python 3.13.8 한 번만 실행합니다.
- `bootstrap-tracking.yml`, `bootstrap-org-project.yml`: 관리자용 수동 실행(`workflow_dispatch`)입니다. 일반 팀원은 실행하지 않습니다.
- 별도 Snapshot CI는 제거했습니다.

## main Merge 정책
현재 확인된 main Ruleset은 PR 필수, 승인 리뷰 0명, 필수 CI status check 없음, main 삭제·non-fast-forward 방지로 구성됩니다.

작성자는 자기 PR을 직접 Merge할 수 있습니다. 동료 리뷰는 권장하되 필수는 아니며, CI는 참고 검사입니다.

`require_extra_approval_for_unattributed_changes` 설정은 활성 상태로 남아 있습니다. 일반 승인자 수와 별도인 조건부 설정입니다. 실제 Merge에서 예상하지 못한 승인 요구가 발생하면 임의 우회하지 말고 Ruleset 화면을 확인합니다.

Classic branch protection API는 연결 권한 제한으로 조회되지 않았으므로 별도 설정이 없다고 단정하지 않습니다. 계정·권한·Ruleset 변경은 별도 승인 대상으로 둡니다.
