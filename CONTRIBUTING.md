# 공동 작업 규칙

1. [팀 사용 가이드](docs/team-guide.html)에서 본인 직무와 작업 순서를 확인합니다.
2. 담당 Issue를 확인하고 본인 고정 브랜치 work/member-01~work/member-06에서 작업합니다.
3. 원본 CSV·개인정보·비밀정보를 보호합니다.
4. 변경한 Python 파일을 직접 실행하고 데이터 구조와 출력 결과를 확인합니다.
5. git diff --check로 공백·줄바꿈 오류를 확인합니다.
6. 필요한 파일만 Commit하고 메시지는 작업명, 작업자명 형식으로 작성합니다.
7. Push origin으로 본인 브랜치에 올리고 base=main인 PR을 생성합니다.
8. PR에는 목적·Issue·변경 파일·실행 결과·한계를 적습니다.
9. 작성자는 자기 PR을 직접 Merge할 수 있습니다. 동료 리뷰는 선택 사항입니다.
10. Merge 후 Issue·Project·포트폴리오의 실제 상태와 링크를 갱신합니다.

## 현재 운영
- Project Status 목표: Backlog / In Progress / Done.
- Milestone M0~M7은 기간 없는 대분류이며 Due date를 사용하지 않습니다.
- 별도의 검수·승인 단계, 장애 업무 View, Blocker 필드는 사용하지 않습니다.
- CI와 tests/는 2026-12-16 결정으로 제거했습니다. 자동 테스트를 새로 만들거나 실행하지 않습니다.
- Force Push, 공유 이력 재작성, 타인 브랜치 변경·삭제, 원본 CSV 덮어쓰기는 금지합니다.
