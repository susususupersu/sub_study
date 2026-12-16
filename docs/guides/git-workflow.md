# GitHub 협업 워크플로

## 기본 원칙
- 본인 고정 브랜치 `work/member-01`~`work/member-06`만 사용합니다.
- main 직접 Push는 금지하고 PR로 통합합니다.
- 작성자가 자기 PR을 직접 Merge할 수 있습니다.
- 동료 리뷰는 권장하되 필수는 아닙니다. CI도 참고용이며 필수 Merge gate가 아닙니다.
- Force Push, 공유 이력 재작성, 타인 브랜치 삭제는 금지합니다.
- 고정 브랜치는 Merge 후에도 삭제하지 않습니다.

## 작업 순서

```bash
git fetch origin
git switch work/member-01
git merge origin/main
# 파일 수정 후
git status
git diff --check
git add <변경 파일>
git commit -m "작업명, M1"
git push origin work/member-01
```

본인 번호로 브랜치와 작업자명을 바꿉니다. 기존 로컬 변경이 있으면 덮어쓰거나 초기화하지 않습니다.

## PR 생성과 직접 Merge
1. base는 `main`, compare는 본인 고정 브랜치로 선택합니다.
2. 목적·변경 파일·테스트·한계를 PR 본문에 적습니다.
3. CI 결과를 확인하고 실패가 있으면 원인을 살펴봅니다. CI 성공은 서버상 필수 Merge 조건이 아닙니다.
4. 작성자가 자기 PR을 직접 Merge합니다.
5. Merge 후에도 고정 브랜치를 유지하고 다음 작업 전에 최신 main을 병합합니다.

## Commit 규칙
`작업명, 작업자명` 형식을 사용합니다.
- `데이터 다운로드, M1`
- `기업구조 EDA, M1`
- `공통 로더 수정, M3`

## 충돌 복구
충돌이 생기면 현재 브랜치·HEAD·미커밋 파일을 먼저 확인합니다. `git reset --hard`, Force Push, Rebase로 공유 이력을 덮어쓰지 않습니다. 타인 브랜치는 수정하지 않습니다.
