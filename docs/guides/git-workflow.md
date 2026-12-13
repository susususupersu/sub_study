# GitHub 6인 공동개발 워크플로

## 기본 원칙
- 기본 브랜치 `main`은 보호한다. 직접 push, force push, reset --hard, main 삭제를 금지한다.
- 개인별 작업공간은 `config/team.json`의 `workspace`로 구분하지만, 장기 개인 브랜치를 운영하지 않는다.
- `branch_prefix`는 개인 식별용 이름공간일 뿐 실제 브랜치가 아니다. 모든 개발 브랜치는 Issue 단위로 만들고 PR 병합 후 정리한다.
- 한 Issue·한 Python 스크립트의 작성 책임자는 한 명으로 정하고, 다른 팀원이 리뷰한다. 공통 `src/`, 스키마, 환경 변경은 별도 Issue로 분리한다.

## 1. 작업 시작
1. PR #44 병합 전에는 `setup/six-role-integration`에서 읽기·실행 검수만 한다. 병합이 승인된 후 GitHub Desktop에서 `main`을 선택하고 Fetch origin/Pull origin을 실행한다.
2. 기존 변경사항이 있으면 내용을 확인하고 커밋하거나 별도 보관한다. 다른 사람의 변경을 덮어쓰지 않는다.
3. 담당 Issue에서 완료 기준, 직무, 데이터 범위, 검수자를 확인한다. 계정이 확정되지 않은 상태에서는 임의로 Assignee를 지정하지 않는다.

## 2. Issue별 단기 브랜치 생성
- `config/team.json`의 담당자 `branch_prefix`를 확인한다.
- 브랜치 이름은 `<branch_prefix>/<issue번호>-<짧은-주제>`로 만든다. 예: `tasks/member-02/123-management-analysis`.
- 브랜치 생성 전 `git ls-remote --heads origin`과 로컬 브랜치 목록을 대조한다. 기존 `work/member-03`처럼 상위 이름의 브랜치가 존재하면 하위 이름을 만들 수 없다. 충돌 시 관리자에게 보고하고 별도 결정 전 이름 변경·삭제를 하지 않는다.
- 같은 Issue를 여러 명이 동시에 수정하지 않는다. 협업이 필요하면 담당자와 파일 범위를 Issue에 명시한다.
- 개인 실습은 `practice/member-XX/<주제>`를 사용하고, 실제 분석 브랜치와 구분한다.

## 3. 개발 및 로컬 검수
1. 담당 직무 Python 스크립트과 개인 작업공간에서 작업한다. 공통 모듈 변경은 영향 범위를 먼저 확인한다.
2. 원본 데이터는 수정하지 않는다. 실제 통계가 아닌 합성 fixture는 합성 자료임을 명시한다.
3. `python scripts/check_environment.py`, `python -m pytest -q`, `python scripts/run_all.py --mode starter`를 실행한다.
4. 관련 Python 스크립트는 터미널에서 다시 실행하여 재현하고, 출력·경로·한글·단위·출처를 확인한다.
5. PR 전에 `git diff --check`, 비밀정보·원본 CSV·불필요한 Python 스크립트 출력 포함 여부를 점검한다.

## 4. Commit 및 Pull Request
- Commit 제목: `feat:`, `fix:`, `data:`, `docs:`, `test:`, `chore:` 중 하나로 시작한다.
- Push는 본인이 작업 중인 Issue 브랜치에만 한다.
- PR 제목에 Issue와 담당 직무를 알아볼 수 있게 적고, 본문에 `Refs #이슈번호` 및 변경 파일·검수 명령·결과·한계·복구 방법을 기록한다. Issue 종료 승인이 별도로 완료된 경우에만 `Closes #이슈번호`를 사용한다.
- 개인 포트폴리오에는 실제 본인 기여, 리뷰, AI 활용 및 테스트 증거만 기록한다.

## 5. 동료 리뷰 및 병합
1. 다른 팀원 1명 이상이 Files changed를 검토한다. 작성자는 본인 PR을 스스로 승인하지 않는다.
2. 리뷰어는 변경 목적, 데이터 계약, 개인정보·비밀정보, 원본 보존, Python 실행 재현 및 테스트 결과를 확인한다.
3. CI 통과 후 저장소 권한과 팀의 승인 절차에 따라 병합한다.
4. 병합 후 `main`을 pull하고 본인 Issue 브랜치를 정리한다. 공유·복구·타인 브랜치는 임의 삭제하지 않는다.

## 6. 충돌 및 복구
- 충돌 시 최신 `main`을 작업 브랜치에 반영하고 양쪽 변경의 의미를 확인한다. Python 파일은 변경 단위로 비교하고 다시 실행한다.
- `reset --hard`, force push, 타인 브랜치 삭제로 해결하지 않는다.
- 복구가 필요하면 원본 커밋·파일 SHA를 보존하고, 변경 전후와 복구 근거를 PR에 기록한다.

## 공식 참고자료
- GitHub Flow: https://docs.github.com/en/get-started/using-github/github-flow
- GitHub Desktop: https://docs.github.com/en/desktop
- Pull Request 리뷰: https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests
