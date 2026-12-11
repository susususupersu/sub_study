# 공동 작업 규칙
[Git 협업](docs/guides/git-workflow.md) · [데이터 규격](docs/specification/data.md) · [AI 가이드](docs/guides/ai.md).

Issue → 단기 Branch → 변경 → 테스트 → PR → 다른 팀원 1명 이상 리뷰 → CI 통과 → 승인 후 병합. main 직접 수정/강제 push 금지. 공통 데이터/환경 변경은 별도 Issue로 분리한다. 원본 및 인증정보 보호. 실제 실행한 검사만 보고. 직무별 코드와 개인 기여는 구분한다.

승인된 데이터만 Git 추적한다. `.work/candidates` 및 CI 임시 파일은 비공개·일회성으로 관리한다. 자동화 테스트 값은 테스트 코드 또는 임시 디렉터리에서 생성하며, Dashboard·분석 Notebook·실제 데이터 폴더에 합성 예시를 남기지 않는다.

2026-12-11 사용자는 clean-start 작업 브랜치의 생성·커밋·push·PR 및 확인된 임시 테스트 산출물 정리를 승인했다. 이 승인은 main 직접 push, force push, 기존 이력 재작성, 팀원 브랜치 삭제, PR 병합, 권한·Project 변경 및 Release를 허용하지 않는다.
