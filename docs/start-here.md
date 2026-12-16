# 팀원 첫 시작

## 1. 준비
- GitHub 계정과 저장소 접근 권한
- GitHub Desktop
- VS Code + Python 확장
- Python **3.13.8**

## 2. 저장소 Clone
GitHub Desktop에서 `susususupersu/sub_study`를 Clone하고 VS Code로 저장소 루트를 엽니다.

## 3. 환경 설치
Windows PowerShell:

```powershell
.\scripts\setup.bat
.\.venv\Scripts\python.exe scripts\check_environment.py
```

Linux/macOS:

```bash
bash scripts/setup.sh
.venv/bin/python scripts/check_environment.py
```

기존 `.venv`가 다른 Python 버전이면 자동 삭제하지 않습니다. 기존 환경을 보존하고 팀에 문의하세요.

## 4. 데이터 작업 폴더 준비

```powershell
.\.venv\Scripts\python.exe scripts/setup_data_workspace.py init
.\.venv\Scripts\python.exe scripts/setup_data_workspace.py status
```

실제 수집한 표만 `data/metadata/dataset_register.csv`에 기록합니다. 빈 템플릿과 작성법은 `data/metadata/README.md`를 확인하세요.

## 5. 분석 시작
1. 본인 직무의 KOSIS 통계표를 선택합니다.
2. KOSIS에서 CSV를 직접 다운로드해 `data/original/NN_domain/`에 보관합니다.
3. 필요하면 `scripts/convert_csv.py`로 UTF-8 변환본을 `data/processed/NN_domain/`에 저장합니다.
4. 본인 `analysis/NN_domain/analysis.py`에서 Python 분석을 진행합니다.
5. 결과를 `outputs/`와 개인 `portfolio/`에 기록합니다.

## 6. Dashboard

```powershell
.\\.venv\\Scripts\\python.exe -m streamlit run dashboard/app.py
```

정제 CSV가 아직 없으면 빈 상태 안내가 표시되는 것이 정상입니다.

## 7. GitHub 작업
본인 `work/member-XX` 브랜치에서 작업하고 PR을 통해 main에 통합합니다. 작성자가 자기 PR을 직접 Merge할 수 있습니다. 자세한 절차는 [Git 협업 안내](guides/git-workflow.md)를 따르세요.
