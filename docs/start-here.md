# 팀원 첫 시작

GitHub와 Python이 처음인 팀원은 아래 순서대로 진행하세요.

## 1. 준비물

- GitHub 계정 및 저장소 접근 권한
- GitHub Desktop
- Visual Studio Code 및 Python 확장
- Python 3.13.8

**주의:** 2026-12-16 현재 main은 아직 Python 3.12입니다. PR #56이 main에 반영된 뒤 팀 공통 설치를 진행합니다. 관리자에게 현재 기준 브랜치를 먼저 확인하세요.

## 2. 저장소 Clone

1. GitHub Desktop을 실행합니다.
2. File → Clone repository를 선택합니다.
3. susususupersu/sub_study를 선택합니다.
4. 저장할 PC 폴더를 지정하고 Clone합니다.
5. VS Code에서 저장소 루트 폴더를 엽니다.

## 3. Python 환경 설치

Windows:

\`\`\`powershell
.\\scripts\\setup.bat
.\\.venv\\Scripts\\python.exe scripts\\check_environment.py
\`\`\`

Linux/macOS:

\`\`\`bash
bash scripts/setup.sh
.venv/bin/python scripts/check_environment.py
\`\`\`

기존 .venv가 다른 Python 버전이면 설치 스크립트가 자동 삭제하지 않습니다. 기존 환경을 보존하고 관리자에게 문의하세요.

## 4. 내 직무 확인

config/team.json과 [6인 역할 안내](guides/six-member-operation.md)에서 내 직무·브랜치·분석 파일을 확인합니다.

- M1: work/member-01
- M2: work/member-02
- M3: work/member-03
- M4: work/member-04
- M5: work/member-05
- M6: work/member-06

본인 고정 브랜치만 사용합니다.

## 5. 데이터 작업 폴더 준비

최초 1회:

\`\`\`powershell
.\\.venv\\Scripts\\python.exe scripts\\setup_data_workspace.py init
\`\`\`

현재 현황 확인:

\`\`\`powershell
.\\.venv\\Scripts\\python.exe scripts\\setup_data_workspace.py status
\`\`\`

실제 수집한 표만 data/metadata/dataset_register.csv에 기록합니다.

## 6. 분석 시작

1. 본인 Issue에서 분석 질문과 완료 기준을 확인합니다.
2. 필요한 KOSIS 통계표를 선택하고 원문 정의·이용조건을 확인합니다.
3. CSV를 data/original/NN_domain/에 보관합니다.
4. 필요한 경우 UTF-8 변환본을 data/processed/NN_domain/에 생성합니다.
5. 본인 analysis/NN_domain/analysis.py에서 Python 분석을 수행합니다.
6. 결과를 outputs/와 개인 portfolio/에 기록합니다.

## 7. Dashboard 실행

\`\`\`powershell
.\\.venv\\Scripts\\python.exe -m streamlit run dashboard/app.py
\`\`\`

정제 CSV가 아직 없으면 빈 상태 안내가 표시될 수 있습니다. 실제 데이터가 없는데 임의의 KPI나 그래프를 만들지 않습니다.

## 8. GitHub 협업

본인 고정 브랜치에서 작업하고 PR을 통해 main에 통합합니다. 작성자는 자기 PR을 직접 Merge할 수 있습니다. 자세한 절차는 [Git 협업 안내](guides/git-workflow.md)를 따릅니다.

## 더 자세히 보기

- [팀 사용 설명서](team-manual.md)
- [팀원용 체크리스트](team-checklists.md)
- [Project 보드 사용법](guides/project-board-howto.md)
- [코드 읽기·import 안내](code-reading-guide.md)
