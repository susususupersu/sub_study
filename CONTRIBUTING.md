# 공동 작업 규칙
[Git 협업](docs/guides/git-workflow.md) · [데이터 규격](docs/specification/data.md) · [AI 가이드](docs/guides/ai.md).

Issue → 단기 Branch → 변경 → 테스트 → PR → 다른 팀원 1명 이상 리뷰 → CI 통과 → 승인 후 병합. main 직접 수정/강제 push 금지. 공통 데이터/환경 변경은 별도 Issue로 분리한다. 원본 및 인증정보 보호. 실제 실행한 검사만 보고. 직무별 코드와 개인 기여는 구분한다.

승인된 데이터만 Git 추적한다. `.work/candidates` 및 CI 임시 파일은 비공개·일회성으로 관리한다. 자동화 테스트 값은 테스트 코드 또는 임시 디렉터리에서 생성하며, Dashboard·분석 Python 스크립트·실제 데이터 폴더에 합성 예시를 남기지 않는다.

2026-12-11 사용자는 clean-start 작업 브랜치의 생성·커밋·push·PR 및 확인된 임시 테스트 산출물 정리를 승인했다. 이 승인은 main 직접 push, force push, 기존 이력 재작성, 팀원 브랜치 삭제, PR 병합, 권한·Project 변경 및 Release를 허용하지 않는다.


## 2026-12-12 최종 실행환경 변경
공통 개발환경은 VS Code + Python 3.12/3.13 + Git + CSV + Streamlit이다. Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI는 공통·개인 작업공간의 필수 구성에서 제외한다. 기존 notebooks/ 21개 파일은 2026-12-13 E 승인에 따라 활성 트리에서 제외하며, 이전 Git 이력과 검증된 백업에 원본을 보존한다. 신규 작업은 analysis/ 아래 .py 파일로 진행한다. 모든 작업은 AI 없이 실행 가능해야 한다. 무료 AI는 선택 사항이고, 관리자 개인 로컬 AI는 별도 프로젝트로만 사용한다. 외부 AI에 미승인 원본·비밀을 보내지 않는다.
