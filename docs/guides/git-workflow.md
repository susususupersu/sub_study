# GitHub 6인 공동개발 워크플로

[한눈에 보는 협업 흐름](../visuals/git-workflow.md) · [첫날 시작](../start-here.md)

## 핵심 원칙

- `main`은 통합 브랜치이며 직접 push·force push·공유 이력 재작성은 금지합니다.
- 팀원은 `config/team.json`에 지정된 고정 브랜치 `work/member-01`~`work/member-06`을 사용합니다.
- **Issue별 새 브랜치를 만들지 않습니다.** 한 번에 하나의 Issue를 본인 고정 브랜치에서 진행합니다.
- 고정 브랜치는 PR 병합 후에도 삭제하지 않습니다. 다음 작업 전에 최신 `origin/main`을 반영합니다.
- 다른 팀원 1명 이상의 승인과 CI 4개 통과 후 승인 권한을 가진 관리자가 병합합니다.

## 협업 흐름도

```mermaid
flowchart TD
    A["main · 최신 기준"] --> B["담당 Issue · 완료 기준"]
    B --> C["본인 work/member-XX"]
    C --> D["코드 · 데이터 · 문서 변경"]
    D --> E["로컬 검사 · diff 검수"]
    E --> F["PR: base main"]
    F --> G["동료 리뷰 1명 이상"]
    G --> H["CI 4개 통과"]
    H --> I{"관리자 병합 승인"}
    I -->|승인| J["main 통합"]
    I -->|보완| C
    J --> K["고정 브랜치 유지 · 최신 main 반영"]
    K --> B
```

## 1. 최초 Clone과 브랜치 연결

1. GitHub Desktop에서 저장소를 Clone하고 Fetch origin/Pull origin으로 최신 `main`을 확인합니다.
2. 기존 로컬 변경사항이 있으면 먼저 보존합니다. 강제 초기화하지 않습니다.
3. 최초 로컬 연결 시 본인 원격 고정 브랜치를 tracking branch로 가져옵니다.

예: member-01:

```bash
git fetch origin
git switch --track origin/work/member-01
git merge origin/main
```

이미 로컬 `work/member-XX`가 있으면 해당 브랜치로 전환한 후 `git fetch origin`과 `git merge origin/main`을 실행합니다. GitHub Desktop에서는 Branch 메뉴에서 본인 고정 브랜치를 선택하고 Update from main을 실행할 수 있습니다.

## 2. 작업 및 로컬 검수

- 담당 Issue, 데이터 범위, 리뷰어, 완료 기준을 확인합니다.
- 한 번에 하나의 Issue만 진행합니다. 공통 `src/`·schema 변경은 별도 Issue로 합의합니다.
- 원본 CSV는 로컬에서 보존하고 승인된 데이터만 Git에 반영합니다.
- 실행: `python scripts/check_environment.py`, `python -m ruff check src scripts dashboard analysis tests`, `python -m pytest -q`, `python scripts/run_all.py --mode starter`.
- `git diff --check`와 비밀·개인정보·원본 포함 여부를 확인합니다.
- Commit 메시지에는 `feat`, `fix`, `data`, `docs`, `test`, `chore` 등을 사용합니다.

## 3. Push와 PR

1. 본인 고정 브랜치에만 push합니다.
2. PR의 base는 `main`, compare는 본인 `work/member-XX`입니다.
3. PR 본문에 연결 Issue, 변경 파일·범위, 테스트 명령·결과, 제한사항, 복구 방법을 기록합니다.
4. Issue 종료가 승인되지 않았다면 `Closes` 대신 `Refs`를 사용합니다.
5. 동료 리뷰 승인 1명 이상과 아래 CI 4개 성공을 확인합니다.
   - `validate (ubuntu-latest, 3.12)`
   - `validate (ubuntu-latest, 3.13)`
   - `validate (windows-latest, 3.12)`
   - `validate (windows-latest, 3.13)`
6. 승인 권한을 가진 관리자가 병합합니다. CI는 사람 리뷰를 대체하지 않습니다.

## 4. 병합 후

- 본인 고정 브랜치를 삭제하지 않습니다.
- `git fetch origin` 후 본인 브랜치에서 `git merge origin/main`을 실행하고 push합니다.
- 다음 Issue를 시작하기 전에 worktree가 clean인지 확인합니다.

## 5. 충돌·복구

- 충돌 전에 현재 브랜치·HEAD·worktree·미커밋 변경을 기록합니다.
- 필요한 경우 별도 백업 또는 새 Clone에서 비교합니다. 원본을 덮어쓰지 않습니다.
- `git reset --hard`, force push, rebase로 공유 이력을 임의 재작성하지 않습니다.
- 타인 고정 브랜치는 변경·삭제하지 않습니다. `recovery/member-02`~`recovery/member-04` 원격 refs는 2026-12-14 백업·복원 검증 후 삭제되어 현재 원격에 없습니다. 관리자 PC의 exact bundle·ZIP은 별도 승인 없이 복원·push하지 않습니다.
- 해결 후 관련 테스트와 diff를 다시 검수합니다.

## 공식 참고

- https://docs.github.com/en/desktop
- https://docs.github.com/en/get-started/using-github/github-flow
- https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests
