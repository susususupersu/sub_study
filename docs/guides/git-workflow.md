# GitHub 6인 공동개발 워크플로

## 기본 원칙
- main은 통합용 보호 브랜치다. 직접 push, force push, 이력 재작성 금지.
- 팀원 6명은 정확히 work/member-01~06 고정 브랜치를 사용한다. config/team.json의 branch_prefix는 실제 브랜치명이며 하위 브랜치 경로를 추가하지 않는다.
- 개인별 작업공간과 직무는 config/team.json을 기준으로 한다. 한 번에 한 Issue만 진행하고 다른 팀원 1명이 리뷰한다.

## 1. 최초 착수
1. GitHub Desktop에서 저장소 Clone 또는 Fetch origin/Pull origin을 실행한다.
2. 기존 미커밋 변경을 먼저 보존한다. 본인 work/member-XX 브랜치를 선택한다. 기존 로컬 브랜치가 원격과 다르면 강제 초기화하지 말고 관리자와 대조한다.
3. main을 최신 상태로 가져오고 본인 작업 브랜치에서 Branch → Update from main (또는 git merge origin/main)을 실행한다. 충돌 시 원본과 변경 의미를 검토한다.
4. 담당 Issue, 데이터 범위, 검수자, 완료 기준을 확인한다.

## 2. 작업 및 검수
- 한 Issue의 작성자는 한 명이다. 공통 src 변경은 별도 Issue로 합의하고 해당 고정 브랜치에서 순차 진행한다.
- 원본 CSV는 로컬에 보존하고 승인된 데이터만 Git에 반영한다.
- python scripts/check_environment.py, python -m pytest -q, python scripts/run_all.py --mode starter 실행. git diff --check 및 원본·비밀·개인정보 포함 여부 확인.
- commit 메시지에 feat/fix/data/docs/test/chore 등을 사용한다. Push는 본인 고정 브랜치에만 한다.

## 3. PR 및 병합
- base=main, compare=본인 work/member-XX. 본문에 Refs #Issue번호, 변경 범위, 테스트, 한계, 복구 방법을 기록한다. 승인 없이 Closes를 사용하지 않는다.
- 다른 팀원 한 명 이상의 승인 및 CI 4개 통과 후 관리자가 승인된 병합을 수행한다. 일반 운영에서 구축용 일시 예외를 재사용하지 않는다.
- 병합 후 고정 브랜치는 삭제하지 않는다. 최신 main을 본인 브랜치에 merge하고 push한다. 다음 Issue 시작 전 변경사항이 없는지 확인한다.
- 개인 실습과 실제 분석 성과를 구분한다. 타인 브랜치와 recovery 브랜치는 변경하지 않는다.

## 4. 충돌 및 복구
- 원본 커밋과 미커밋 변경을 먼저 보존하고, 충돌을 해결한 뒤 테스트한다. reset --hard나 force push로 해결하지 않는다.
- 기존 work/member-03의 독립 이력은 보존한다. 최초 구축에서는 최신 운영 트리와 독립 이력을 연결하며 구형 Notebook/DB를 활성 트리에 재도입하지 않는다.

## 공식 참고
- https://docs.github.com/en/desktop
- https://docs.github.com/en/get-started/using-github/github-flow
- https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests
