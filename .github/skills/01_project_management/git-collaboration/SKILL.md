---
name: git-collaboration
description: "Git 협업·PR·충돌 복구"
---
# git-collaboration

## 적용 조건
Git 협업이나 충돌 복구가 필요할 때 사용합니다. AGENTS.md와 docs/team-guide.html을 먼저 확인합니다.

## 수행
1. 현재 브랜치·미커밋 파일을 확인합니다.
2. 본인 고정 브랜치 work/member-01~06을 사용합니다.
3. main의 최신 변경을 확인하고 기존 로컬 변경을 보존합니다.
4. 변경 파일을 직접 실행하고 결과를 확인합니다.
5. Commit 후 본인 브랜치에 Push합니다.
6. base=main인 PR을 만듭니다.
7. 작성자가 자기 PR을 직접 Merge할 수 있습니다. 동료 리뷰는 선택 사항이며 CI 필수 조건이 아닙니다.
8. Merge 후 Issue·Project·Portfolio를 갱신합니다.

## 주의
main 직접 Push, Force Push, reset --hard, 공유 이력 재작성, 타인 브랜치 변경·삭제를 하지 않습니다. 충돌 시 현재 상태를 보존하고 원인을 확인합니다.
