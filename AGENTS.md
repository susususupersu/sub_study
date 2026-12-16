# sub_study 공통 작업 규칙

## 1. 목적과 환경
6명이 KOSIS 중견기업 통계를 직무별로 분석하고 결과를 통합한다.
- 공통 환경: VS Code + Python 3.13.8 + CSV + Git/GitHub + Streamlit.
- Jupyter, SQL/PostgreSQL, 공통 Ollama·로컬 AI, 초기 ML은 제외한다.
- AI는 선택 사항이다. 작성자는 AI가 제안한 코드와 분석을 직접 이해해야 하며, 관련 스킬은 ai/skill-index.md에서 확인한다.

## 2. 팀과 브랜치
- 6개 직무와 고정 브랜치는 config/team.json을 기준으로 한다.
- work/member-01~work/member-06 외의 임의 작업 브랜치를 만들지 않는다.
- main 직접 Push, Force Push, 공유 이력 재작성, 타인 브랜치 변경·삭제는 금지한다.
- 담당 Issue를 확인하고 본인 브랜치에서 작업한 뒤 main 대상 PR을 만든다.
- PR 작성자는 자기 PR을 직접 Merge할 수 있다. 동료 리뷰는 권장하지만 필수는 아니다. CI도 참고 검사이며 필수 병합 조건이 아니다.

## 3. 데이터
- KOSIS 통계표는 팀원이 직접 선택하고 수동 다운로드한다. 전체 후보 목록을 자동으로 확정하거나 137개·117개를 임의로 통합하지 않는다.
- 실제 다운로드한 통계표만 data/metadata/dataset_register.csv에 기록한다.
- 원본 CSV는 data/original/에 보존하고 수정·덮어쓰기하지 않는다.
- 원본은 기본적으로 Git에 올리지 않는다. 재배포 권리가 확인된 정제 자료만 공유한다.
- 출처·table_id·기간·모집단·단위·파일 경로·담당자·이용조건을 확인한다. 모르는 값은 추측하지 않는다.
- 합성과 실제 데이터를 구분한다. 실제 수치나 성과를 임의로 만들지 않는다.
- 데이터 병합 전 모집단·기간·분류·단위·분모와 Join Key를 확인하고, safe_merge의 cardinality 검사를 사용한다. 원본·결과 해시는 필요한 경우 SHA256으로 확인한다.

## 4. 코드 작성
- 공통 코드는 src/, 직무별 코드는 analysis/01_structure~06_finance에 둔다.
- 데이터 로딩은 재사용 가능한 함수로 작성하고, 함수명은 M{번호}_{파일특징} 형식을 따른다.
- 변수명은 의미가 드러나는 snake_case로 작성하고 주요 처리에는 짧은 주석을 남긴다.
- Commit 메시지는 작업명, 작업자명 형식으로 작성한다. 예: 데이터 다운로드, M1.
- 원본 파일과 미커밋 변경을 보호한다. 기존 파일을 덮어쓰기 전에 확인한다.

## 5. 포트폴리오
개인 README에 실제 분석 질문, 데이터 출처·기간·단위, 방법, 결과, 본인 기여, 한계, Issue/PR/Commit 증거를 기록한다. LLM은 초안 작성만 보조하며 실제 기여와 수치는 사람이 검증한다.

## 6. 실행과 검수
- 설치: scripts/setup.bat (Windows), bash scripts/setup.sh (Linux/macOS).
Windows에서는 \.venv\\Scripts\\python.exe, Linux/macOS에서는 .venv/bin/python을 사용합니다.
- 환경 확인: \.venv\\Scripts\\python.exe scripts/check_environment.py.
- 테스트: \.venv\\Scripts\\python.exe -m pytest -q.
- 코드 검사: \.venv\\Scripts\\python.exe -m ruff check src scripts dashboard analysis tests.
- 변경 후 실제 실행 결과와 한계를 기록한다. 작업 완료·검수 완료·최종 승인을 구분한다.

## 7. 사용하지 않는 보조 기능
기존 자동 KOSIS 인벤토리·137개 분류·복잡한 승인 대장·백업/복원·6-PC 시뮬레이션은 기본 업무 흐름에 포함하지 않는다. 관련 과거 소스는 구조 검토가 끝날 때까지 보존할 수 있지만 신규 작업의 필수 절차로 사용하지 않는다.
