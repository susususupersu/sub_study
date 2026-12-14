# 신규 팀원 첫 시작

> 이 문서는 README 다음에 여는 **실행용 시작 안내**입니다. 상세한 원리·예외·데이터 규칙은 [팀원 통합 사용 설명서](team-manual.md)를 참고하세요.

[팀원 통합 착수 가이드](team-onboarding.md) · [시각 가이드 전체](visuals/README.md) · [저장소 구조도](repository-map.md) · [통합 운영설명서](team-manual.md)

## 전체 진행 흐름

```mermaid
flowchart TD
    A["1. 저장소 Clone"] --> B["2. Python 환경 설치"]
    B --> C["3. 환경 · 테스트 확인"]
    C --> D["4. 담당 직무와 Issue 확인"]
    D --> E["5. 개인 고정 브랜치 선택"]
    E --> F["6. 분석 · 데이터 검수"]
    F --> G["7. PR 작성"]
    G --> H["동료 리뷰 1명 + CI 4개"]
    H --> I["관리자 승인 후 main 병합"]
```

## 1. 준비물

- GitHub 계정 및 저장소 접근 권한
- [GitHub Desktop](https://desktop.github.com/)
- [Visual Studio Code](https://code.visualstudio.com/)와 Python 확장
- Python 3.12 권장(기본), 3.13 지원
- 유료 AI, API 키, Jupyter, Notebook, SQL, PostgreSQL, Ollama는 필요하지 않습니다.

## 2. 저장소 받기

1. GitHub Desktop에서 [sub_study 저장소](https://github.com/susususupersu/sub_study)를 Clone합니다.
2. VS Code에서 저장소 루트 폴더를 엽니다.
3. 이미 기존 폴더나 개인 작업이 있다면 덮어쓰거나 초기화하지 말고 먼저 별도로 보존합니다.
4. 최초 통합은 완료되어 기본 작업 기준은 `main`입니다. Fetch/Pull로 최신 상태를 확인합니다.

## 3. 설치와 환경 검수

Windows PowerShell에서 저장소 루트 기준으로 실행합니다.

```powershell
.\scripts\setup.bat
.\.venv\Scripts\python.exe scripts\check_environment.py
.\.venv\Scripts\python.exe -m ruff check src scripts dashboard analysis tests
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe scripts\run_all.py --mode starter
.\.venv\Scripts\python.exe scripts\setup_data_workspace.py init
.\.venv\Scripts\python.exe scripts\setup_data_workspace.py status
```

- `init`은 최초 작업대 준비 시 실행합니다. 이후에는 `status`로 상태를 확인합니다.
- Linux/macOS는 `bash scripts/setup.sh`와 `.venv/bin/python`을 사용합니다.
- 설치·테스트가 실패하면 기존 `.venv`, 원본 CSV, 개인 파일을 삭제하지 말고 오류와 환경 정보를 기록합니다.
- 상세 설치·문제 해결은 [공통 실행환경 가이드](guides/setup.md)를 따릅니다.

## 4. Dashboard 확인

```powershell
.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py
```

통합 홈과 직무별 6개 페이지가 열리는지 확인합니다. 승인 데이터가 아직 없으면 실제 KPI가 비어 있거나 준비 상태만 표시되는 것이 정상입니다. 확인 후 본인이 실행한 서버를 `Ctrl+C`로 종료합니다.

## 5. 담당 직무와 업무 확인

먼저 [6인 직무·담당 Issue 공식 제목표](guides/six-member-operation.md)에서 본인 역할, GitHub에 등록된 담당 Issue 제목, 분석 경로와 Dashboard 페이지를 확인합니다. 실제 GitHub 계정·담당자·검수자는 팀 회의에서 합의하기 전까지 임의로 배정하지 않습니다.

공통 기반 업무:
- [M0] [6인 GitHub 운영환경·Projects·Milestones·Labels 정비](https://github.com/susususupersu/sub_study/issues/6)
- [M1] [6인 Python·VS Code·Git 개발환경 재현](https://github.com/susususupersu/sub_study/issues/7)
- [M1] [CSV/Python 공통 데이터 파일 환경 및 백업·복원 검수](https://github.com/susususupersu/sub_study/issues/8)
- [M2] [KOSIS 통계표 전수 목록·메타데이터 및 6개 직무 분류](https://github.com/susususupersu/sub_study/issues/9)
- [M2] [6개 직무별 KOSIS 원본 수집·메타데이터·CSV 실증](https://github.com/susususupersu/sub_study/issues/10)
- [M3] [공통 CSV 규격·Python 처리·품질검수 인프라](https://github.com/susususupersu/sub_study/issues/11)

담당 Issue와 완료 기준을 확인한 뒤 한 번에 하나의 Issue를 진행합니다. 실제 데이터 수집·적재·분석은 담당 팀원이 공식 원문과 권리를 확인한 후 수행합니다.

## 6. 개인 고정 브랜치에서 작업

각 팀원은 `config/team.json`에 등록된 본인 고정 브랜치 `work/member-01`~`work/member-06`을 사용합니다. Issue마다 새로운 브랜치를 만들지 않습니다.

최초 로컬 브랜치 연결 예시:

```bash
git fetch origin
git switch --track origin/work/member-01
git merge origin/main
```

위 예시의 `member-01`은 본인 번호로 바꿉니다. 이미 로컬 브랜치가 있다면 해당 브랜치로 전환한 뒤 최신 `origin/main`을 병합합니다. 강제 초기화·force push·타인 브랜치 변경은 금지합니다.

## 7. PR과 통합

1. 본인 고정 브랜치에서 변경하고 관련 테스트를 실행합니다.
2. GitHub에서 base=`main`, compare=본인 `work/member-XX`로 PR을 엽니다.
3. 변경 범위, 연결된 Issue, 테스트 결과, 제한사항, 복구 방법을 기록합니다.
4. 다른 팀원 1명 이상의 리뷰 승인과 CI 4개 통과를 확인합니다.
5. 승인 권한을 가진 관리자가 병합합니다. 병합 후에도 고정 브랜치는 삭제하지 않고 최신 main을 반영합니다.

세부 규칙은 [Git 협업 워크플로](guides/git-workflow.md), 데이터 검수는 [데이터 착수](guides/data-acquisition.md)와 [권리 검수](guides/data-rights.md)를 확인하세요.

## 문제가 생겼을 때

- 기존 파일·가상환경·원본 데이터를 삭제하지 않습니다.
- `git reset --hard`, force push, 이력 재작성으로 충돌을 해결하지 않습니다.
- 오류 메시지, 실행 명령, Python 버전, 현재 브랜치, 재현 단계를 기록해 팀에 공유합니다.
- 실제 검수하지 않은 항목을 완료로 표시하지 않습니다.
