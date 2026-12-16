# GitHub 협업 워크플로

## 기본 원칙

- 본인 고정 브랜치 work/member-01~work/member-06만 사용합니다.
- main 직접 Push는 금지하고 PR로 통합합니다.
- 작성자가 자기 PR을 직접 Merge할 수 있습니다.
- 동료 리뷰는 권장·선택 사항이며 필수 Approve 조건이 아닙니다.
- CI는 2026-12-16 결정으로 제거합니다. PR에 자동 검사 결과가 표시되지 않는 것이 정상입니다.
- Force Push, 공유 이력 재작성, 타인 브랜치 삭제는 금지합니다.
- 고정 브랜치는 Merge 후에도 삭제하지 않습니다.

## 작업 시작

GitHub Desktop에서 본인 고정 브랜치를 선택합니다. 변경 전에는 현재 브랜치와 미커밋 파일이 있는지 확인합니다.

\`\`\`bash
git status
git fetch origin
git switch work/member-01
git merge origin/main
\`\`\`

본인 번호로 브랜치 이름을 바꿉니다. 기존 로컬 변경이 있으면 덮어쓰거나 초기화하지 않습니다.

## 작업 저장

1. 변경 파일을 직접 실행합니다.
2. 결과 파일·데이터·Dashboard를 확인합니다.
3. git diff --check를 실행합니다.
4. 필요한 파일만 선택해 Commit합니다.
5. Push origin으로 본인 원격 브랜치에 올립니다.

Commit 메시지 예시:
- 데이터 다운로드, M1
- 기업구조 EDA, M1
- 공통 로더 수정, M3

## PR 생성과 직접 Merge

1. base는 main, compare는 본인 고정 브랜치로 선택합니다.
2. PR 본문에 목적·연결 Issue·변경 파일·실행 결과·한계를 적습니다.
3. 원본 데이터·개인정보·비밀정보가 포함되지 않았는지 확인합니다.
4. 변경 범위와 결과를 확인합니다.
5. 작성자가 자기 PR을 직접 Merge합니다.
6. Merge 후에도 고정 브랜치를 유지하고 다음 작업 전에 최신 main을 반영합니다.
7. Issue와 Project 상태를 실제 완료 여부에 맞게 갱신합니다.

## Merge 방식

현재 Ruleset은 Merge commit, Squash, Rebase를 허용합니다. 팀에서 별도 방식을 확정하기 전에는 기존 PR과 동일한 방식으로 임의 변경하지 말고 관리자와 확인합니다.

## 충돌 복구

충돌이 생기면 현재 브랜치·HEAD·미커밋 파일을 먼저 확인합니다. git reset --hard, Force Push, Rebase로 공유 이력을 덮어쓰지 않습니다. 타인 브랜치는 수정하지 않습니다.

## CI·테스트가 없는 현재 운영

2026-12-16 결정으로 validate.yml과 tests/를 제거합니다. PR의 Checks에 자동 CI가 나타나지 않는 것이 정상입니다. 변경한 코드를 직접 실행하고 출력·데이터 구조·Dashboard를 확인합니다.
