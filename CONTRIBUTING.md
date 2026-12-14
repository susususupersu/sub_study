# 공동 작업 규칙

처음 참여하는 팀원은 [첫날 시작](docs/start-here.md)을 따릅니다. 전체 절차는 [GitHub 6인 공동개발 워크플로](docs/guides/git-workflow.md), 데이터 규칙은 [데이터 명세](docs/specification/data.md), AI 사용은 [AGENTS.md](AGENTS.md)와 [AI 가이드](docs/guides/ai.md)를 기준으로 합니다.

## 기본 협업 규칙

1. 담당 Issue와 완료 기준을 확인하고 한 번에 하나의 Issue를 진행합니다.
2. \`config/team.json\`에 지정된 본인 고정 브랜치 \`work/member-01\`~\`work/member-06\`을 사용합니다. Issue별 새 브랜치를 만들지 않습니다.
3. 원본·비밀·개인정보를 보호하고 승인된 데이터만 Git에 반영합니다.
4. 변경 후 관련 검사와 \`git diff --check\`를 실행하고 실제 결과를 기록합니다.
5. PR은 base=\`main\`, compare=본인 고정 브랜치로 제출합니다.
6. 다른 팀원 1명 이상의 승인과 CI 4개 통과 후 승인 권한을 가진 관리자가 병합합니다.

main 직접 push, force push, 공유 이력 재작성, 타인 브랜치 삭제는 금지합니다. 고정 브랜치는 병합 후에도 유지하고 다음 작업 전에 최신 main을 반영합니다.

자동화 테스트용 합성값은 테스트 코드 또는 임시 디렉터리에서만 생성합니다. Dashboard·분석 결과·실제 데이터 경로에 실제 통계처럼 보이는 합성 예시를 남기지 않습니다.

공통 환경은 VS Code + Python + CSV + GitHub + Streamlit입니다. Jupyter/Notebook, SQL/PostgreSQL, 공통 로컬 AI 및 유료 AI 구독은 요구하지 않습니다.
