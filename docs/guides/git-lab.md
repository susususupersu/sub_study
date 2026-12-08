# Git 5인 실습 (실제 프로젝트의 첫 주)
목표: 모두 Branch, Commit, Push, PR, Review, Merge를 직접 수행. 실제 데이터와 공통 코드는 수정하지 않는다.
1. GitHub Desktop에서 Clone, main Fetch/Pull.
2. 담당 Issue #7에서 개인 실습 branch `practice/<github-id>-01` 생성. portfolio/member_0N/README.md에 본인 실습 기록만 추가. 공개할 정보만 기입.
3. Commit 및 Push 후 PR 생성. 검수 전 병합하지 않는다. 동료가 Files changed에서 diff 검토 및 재현.
4. 테스트 통과 후 병합. main pull 및 완료 branch 삭제.
5. 충돌 실습은 main이 아닌 두 실습 branch에서 진행. 동일 연습 문서의 같은 줄을 서로 다르게 수정해 한 연습 branch에 병합을 시도. GitHub Desktop에서 충돌을 확인, VS Code Merge Editor로 양쪽 변경의 의미를 살려 해결, 재검수. 실습 branch는 main에 병합하지 않는다.
6. 되돌리기 실습: 개인 branch에서 revert commit으로 변경을 취소. reset --hard, force push, 공용 branch 삭제 금지.
7. Issue에 각자의 PR/리뷰/테스트 및 설명을 기록.
공식 문서: https://docs.github.com/en/desktop , https://docs.github.com/en/get-started/using-github/github-flow
