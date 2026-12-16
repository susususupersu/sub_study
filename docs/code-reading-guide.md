# 초보자용 코드 읽기·import 사용 안내

## 1. 추천해서 읽을 순서

1. README.md: 프로젝트 목적과 첫 실행
2. config/team.json: M1~M6 직무·분석 폴더·브랜치
3. scripts/setup.bat: Python 3.13.8 가상환경 설치
4. scripts/setup_data_workspace.py: 데이터 폴더와 빈 수집 목록 준비
5. src/config.py: 저장소 루트 경로 ROOT
6. src/data.py: CSV 로딩·병합 공통 함수
7. analysis/01_structure/analysis.py 등: 직무별 분석 진입점
8. dashboard/app.py와 dashboard/pages/: 결과 표시

## 2. src는 왜 있고, 어떻게 가져오나?

src/는 여러 파일이 반복해서 사용하는 공통 Python 기능을 모아 둔 패키지입니다. src/__init__.py가 있으므로 from src.모듈 import 함수 형태로 가져옵니다.

```python
# 방법 A: 필요한 함수만 직접 가져오기(초보자에게 추천)
from src.data import load_csv, safe_merge
from src.config import ROOT

# 방법 B: 모듈 전체를 별칭으로 가져오기
import src.data as data_tools

frame = load_csv("data/processed/01_structure/company_size.csv")
frame = data_tools.load_csv("data/processed/01_structure/company_size.csv")
```

- from src.data import load_csv: src/data.py에서 load_csv 함수만 가져옵니다.
- import src.data as data_tools: src.data 모듈을 data_tools라는 이름으로 가져옵니다.
- ROOT: 프로젝트 최상위 폴더이므로 PC마다 다른 절대경로를 직접 적지 않아도 됩니다.

## 3. 실제 직무 분석 파일에서 쓰는 예시

```python
# analysis/01_structure/analysis.py
from pathlib import Path
import sys

# 이 파일을 직접 실행하면 Python이 analysis/01_structure를 먼저 찾습니다.
# 저장소 루트를 검색 경로에 추가해야 src 패키지를 찾을 수 있습니다.
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.config import ROOT  # noqa: E402
from src.data import load_csv, safe_merge  # noqa: E402
from src.visualization import configure  # noqa: E402

DATA_FILE = ROOT / "data" / "processed" / "01_structure" / "company_size.csv"

def M1_company_size_employees():
    # dtype="string": 코드의 선행 0 보존
    # keep_default_na=False: 문자 "NA"를 임의 결측치로 바꾸지 않음
    return load_csv(DATA_FILE, dtype="string", keep_default_na=False)

if __name__ == "__main__":
    frame = M1_company_size_employees()
    print(frame.head())
```

실제 KOSIS 표를 선정하기 전에는 company_size.csv와 함수 이름을 예시로만 봅니다. 데이터가 정해지면 실제 파일명·컬럼·단위를 반영합니다.

## 4. 내가 만든 함수를 다른 팀원이 가져다 쓰게 하기

12/14 회의 규칙은 함수명 M1_파일특징 형태, 의미 있는 변수명, 주요 코드 설명 주석, 데이터 로딩 함수 재사용입니다.

M1이 공통으로 쓸 로더를 만들면 위치는 다음처럼 둡니다.

```text
analysis/
└── members/
    └── member_01/
        ├── __init__.py
        └── data_loader.py   # M1이 만든 재사용 로더
```

```python
# analysis/members/member_01/data_loader.py
from pathlib import Path
from src.data import load_csv

def M1_company_size_employees(csv_path: str | Path):
    """M1이 선정한 기업 규모·종사자 수 CSV를 문자열 기준으로 읽습니다."""
    return load_csv(csv_path, dtype="string", keep_default_na=False)
```

M2가 이 함수를 쓰려면:

```python
from analysis.members.member_01.data_loader import M1_company_size_employees

company_size = M1_company_size_employees(
    "data/processed/01_structure/company_size.csv"
)
```

이 경로는 Python package import를 위해 analysis/__init__.py, analysis/members/__init__.py, analysis/members/member_01/__init__.py를 둡니다. 현재는 패키지 틀만 준비하며, 실제 KOSIS 표 선정 후 data_loader.py와 함수는 담당자가 만듭니다. 표를 정하기 전에 가짜 데이터 로더를 미리 만들지 않습니다.

## 5. 현재 공통 src 함수

| 모듈 | 함수·값 | 역할 | 일반 사용 |
|---|---|---|---|
| src.config | ROOT | 저장소 루트 경로 | 자주 사용 |
| src.team | load_team_config() | 6인 설정 읽기·검증 | 설정 변경 시 |
| src.team | member_for_domain() | 분야 코드로 담당 설정 찾기 | 필요 시 |
| src.data | load_csv() | UTF-8 BOM/CP949 CSV 읽기 | 자주 사용 |
| src.data | safe_merge() | 키·중복·결합 관계 검사 후 DataFrame 병합 | 비교 가능할 때 |
| src.analysis | preview_domain() | 정제 CSV 미리보기·기본 요약 | 시작 점검 |
| src.visualization | configure() | 설치된 한글 폰트 적용 | 그래프 작성 시 |

src.data에는 과거 데이터 계약에서 쓰던 standardize(), checked_merge(), approved_merge_rows(), read_source(), reshape_annual() 등도 남아 있습니다. 기본 분석에서 자동으로 호출하지 않습니다. 실제 표 구조와 팀 데이터 표준을 합의한 후 필요한 함수만 선택합니다.

## 6. 공통 모듈과 과거 모듈 구분

신규 분석에서 기본으로 가져올 모듈은 config, team, data, analysis, visualization입니다.

collection.py, data_workspace.py, domain_assignment.py, repository.py, backup_restore.py는 과거 자동 수집·전체 후보 자동 분류·복잡한 승인/백업 흐름의 잔존 모듈입니다. 새 팀원은 사용하지 않습니다. 삭제 여부는 실제 import·테스트 의존성을 확인하고 별도 결정합니다.

## 7. 실행 순서

```powershell
# 1) 처음 한 번: Python 3.13.8 가상환경 설치
.\scripts\setup.bat

# 2) 처음 한 번: 직무별 데이터 폴더와 빈 목록 준비
.\.venv\Scripts\python.exe scripts\setup_data_workspace.py init

# 3) 언제든: 수집·정제 데이터 현황 확인
.\.venv\Scripts\python.exe scripts\setup_data_workspace.py status

# 4) 필요할 때: 원본 CSV를 processed로 UTF-8 변환
.\.venv\Scripts\python.exe scripts\convert_csv.py --input data/original/01_structure/source.csv --output data/processed/01_structure/source.csv

# 5) 공통 시작 스크립트 점검(개인 초안은 실행하지 않음)
.\.venv\Scripts\python.exe scripts\run_all.py --mode starter

# 6) Dashboard
.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py
```

convert_csv.py는 인코딩 변환 도구입니다. 의미·단위·분류·결측 해석을 자동으로 결정하지 않습니다. 원본은 그대로 보존하고 정제·분석은 직무별 Python 코드에서 수행합니다.
