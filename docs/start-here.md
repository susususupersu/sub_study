# 첫날 시작
1. GitHub Desktop에서 Clone, VS Code로 루트 열기. [설치](guides/setup.md).
2. Python 3.12 기본 또는 3.13 지원 .venv 선택, 환경 검사 및 pytest, 00_environment Notebook 실행.
3. [협업 규칙](guides/git-workflow.md), [AI 지침](../AGENTS.md), [스킬 선택](../ai/skill-index.md) 읽기.
4. Issue #6~#7 공통 환경, #9~#11 데이터 목록/수집/처리 인프라, #12~#16 직무별 분석 업무, #17~#20 통합/산출물/검수. #12 경영기획, #13 경영관리, #14 인사, #15 전략기획, #16 마케팅으로 정비한다. 재무·회계·총무 전용 Issue는 별도 생성이 필요하다. #8 PostgreSQL은 과거 기록으로 보존하고 현재 운영에서는 제외한다.
5. [데이터 착수](guides/data-acquisition.md), [권리 검수](guides/data-rights.md), [전처리](guides/data-processing.md).
6. 직무별 Notebook 및 Dashboard 실행, 검수된 데이터만 사용한다.
현재 6인 clean-start PR을 검수 중이다. PR 병합 후 main을 Clone하고, 실제 KOSIS 데이터 및 6인 환경 검수는 팀원이 수행한다.
