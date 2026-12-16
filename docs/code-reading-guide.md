# 초보자용 코드 읽기·import 사용 안내

이 문서는 현재 저장소의 실제 함수와 실행 파일을 기준으로 설명합니다. 코드 예시가 현재 존재하지 않는 경우에는 반드시 **예시/추가 예정**이라고 표시합니다.

## 1. 읽는 순서

1. `README.md`: 프로젝트 목적·환경·실행 명령
2. `config/team.json`: M1~M6 직무·브랜치·분석 경로
3. `scripts/setup.bat`: Python 3.13.8 환경 설치
4. `scripts/setup_data_workspace.py`: 데이터 폴더와 빈 수집 목록 준비
5. `src/config.py`: 저장소 루트 `ROOT`
6. `src/console.py`: 한국어 콘솔 출력 보정
7. `src/team.py`: 6인 설정 검증
8. `src/data.py`: CSV 읽기·병합
9. `analysis/01_structure/analysis.py` 등: 직무별 실행 진입점
10. `dashboard/app.py`, `dashboard/components/`: 결과 조회 화면

## 2. src/는 공통 함수 창고

`src/`는 결과 CSV를 저장하는 폴더가 아닙니다. 여러 분석 코드가 반복해서 사용할 Python 함수와 설정을 한 곳에 두는 패키지입니다.

~~~python
# 필요한 함수만 가져오기: 처음 배우는 팀원에게 추천
from src.data import load_csv, safe_merge
from src.config import ROOT

# 모듈 전체를 별칭으로 가져오기
import src.data as data_tools

# ROOT를 사용하면 PC마다 다른 절대경로를 하드코딩하지 않아도 됩니다.
csv_path = ROOT / "data" / "processed" / "01_structure" / "company.csv"
frame = load_csv(csv_path, dtype="string", keep_default_na=False)
# 같은 함수는 별칭으로도 호출할 수 있습니다.
frame = data_tools.load_csv(csv_path)
~~~

- `from src.data import load_csv`: `src/data.py`에서 `load_csv` 함수만 가져옵니다.
- `from src.data import load_csv, safe_merge`: 두 함수를 한 번에 가져옵니다.
- `import src.data as data_tools`: 모듈 전체를 별칭으로 가져와 `data_tools.load_csv()`처럼 씁니다.
- `ROOT`: 저장소 최상위 폴더를 나타내는 `Path` 객체입니다.

## 3. 현재 실제 실행 파일은 무엇을 하나?

### 환경 확인
`analysis/00_environment.py` → `scripts.check_environment.main()`

- Python 버전이 정확히 3.13.8인지 확인합니다.
- 필수 패키지가 설치되어 있는지 검사합니다.
- 현재 필수 패키지: numpy, pandas, scipy, matplotlib, streamlit, plotly, yaml.

### 데이터 폴더 확인
`analysis/00_data_setup.py` → `scripts.setup_data_workspace.workspace_status()` → `print_status()`

- 6개 직무별 원본·정제 CSV 수를 셉니다.
- `dataset_register.csv`에 작성된 실제 수집 기록 수를 확인합니다.
- 데이터를 내려받거나 수정하지 않습니다.

### 직무별 분석 진입점
현재 `analysis/01_structure/analysis.py`의 실제 핵심 호출은 다음과 같습니다.

~~~python
from src.analysis import preview_domain

if __name__ == "__main__":
    preview_domain("structure")
~~~

M2~M6 파일도 같은 방식으로 각 분야 코드를 전달합니다. 현재는 정제 CSV가 있는지와 기본 요약을 보여주는 시작점입니다. 실제 분석 질문·변수·통계기법은 실제 KOSIS 표를 선택한 뒤 담당자가 작성합니다.

### 통합 확인
`analysis/99_integration/integration.py`는 `data/processed/*/*.csv` 파일 목록을 보여줍니다. **자동으로 파일을 합치지 않습니다.** 모집단·기간·산업분류·단위·분모·결합키가 비교 가능한지 사람이 확인해야 합니다.

## 4. src 모듈별 실제 함수

| 모듈 | 함수·값 | 역할 | 사용 구분 |
|---|---|---|---|
| `src.config` | `ROOT` | 저장소 최상위 경로 | 기본 |
| `src.console` | `ensure_console_encoding(stream)` | 한국어를 출력할 수 없는 콘솔만 UTF-8로 재설정 | 출력 함수에서 사용 |
| `src.team` | `load_team_config()` | 6명, 순서, 직무 코드, 고정 브랜치, 필수 설정 검증 | 기본 |
| `src.team` | `member_for_domain(domain_code)` | 분야 코드에 해당하는 팀원 설정 조회 | 기본 |
| `src.data` | `load_csv(path, ...)` | UTF-8 BOM·CP949 CSV 읽기; dtype·NA 처리 옵션 | 기본 |
| `src.data` | `safe_merge(left, right, on, ...)` | 명시적 Join Key·결측 키·병합 cardinality 확인 | 필요할 때 |
| `src.analysis` | `preview_domain(domain)` | 직무별 정제 CSV 미리보기·숫자 열 기초 통계 | 시작 확인 |
| `src.visualization` | `configure()` | 설치된 한글 폰트 탐색 및 Matplotlib 설정 | 그래프 작성 시 |

### src.data에 남아 있는 과거 데이터 계약 함수

아래 함수는 현재 기본 흐름에서 자동 호출되지 않습니다. 표준 관측값 계약이나 승인형 병합 규칙을 실제로 도입하기 전에는 임의로 사용하지 마세요.

| 함수 | 과거 기능 |
|---|---|
| `standardize()` | 명시적 매핑·상수·결측 코드로 관측값 표준화 |
| `validate_observations()` | 표준 관측값 필드·키·결측 사유 검증 |
| `require_lf_cells()` | CSV 셀 안의 CR 문자 검사 |
| `sha256_file()` | 파일 SHA-256 해시 계산 |
| `approved_merge_rows()` | 승인 대장의 완전성·중복·결합키 확인 |
| `checked_merge()` | 승인 대장에 등록된 병합만 실행 |
| `read_source()` | 명시된 인코딩·구분자·헤더 행으로 원본 읽기 |
| `reshape_annual()` | 명시된 연도 열 매핑을 세로형으로 변환 |
| `combine_observations()` | 검증된 표준 관측값 여러 개를 결합 |

## 5. scripts의 함수와 역할

| 파일·함수 | 하는 일 |
|---|---|
| `scripts/check_environment.py: find_missing_modules()` | 필수 모듈별 import 가능 여부 확인 |
| `scripts/check_environment.py: main()` | Python 3.13.8과 패키지 검사 실행 |
| `scripts/setup_data_workspace.py: workspace_status()` | 직무별 CSV·메타데이터 현황 계산 |
| `scripts/setup_data_workspace.py: initialize_data_workspace()` | 6개 직무 원본·정제 폴더와 빈 register 생성; 기존 register는 덮어쓰지 않음 |
| `scripts/setup_data_workspace.py: print_status()` | 한국어 현황 출력 |
| `scripts/convert_csv.py: main()` | 입력·출력 경로·덮어쓰기 여부 확인 후 UTF-8 변환 |
| `scripts/run_all.py: starter_scripts()` | 공통 시작 파일 9개 목록 구성 |
| `scripts/run_all.py: main()` | 9개 공통 시작 파일 실행; 개인 practice.py는 실행하지 않음 |

`scripts/bootstrap_org_project.py`는 조직 GitHub Project를 설정하는 관리자 도구입니다. 기본 실행은 계획 출력, `--check`는 읽기 전용, `--apply`는 실제 GitHub 변경을 수행합니다. 별도 승인 없이 `--apply`를 사용하지 않습니다.

## 6. Dashboard가 실제로 하는 일

- `dashboard/app.py`: 통합 홈, 팀원 수, 원본·정제 CSV 수, 직무별 페이지 링크
- `dashboard/components/overview.py: workspace_summary()`: CSV 파일 수 집계
- `dashboard/components/common.py: domain_page()`: 해당 직무의 정제 CSV 선택, 행·열 수, 데이터 미리보기, 숫자 열 기초 통계, year 열이 있을 때 간단한 선 그래프
- `dashboard/pages/1_structure.py` 등: 직무 코드와 화면 제목 전달

현재 Dashboard는 분석 결과 조회용 시작 화면입니다. KOSIS 후보 자동 검색, 승인·배정 대장, 자동 통계 해석 기능은 현재 화면에 없습니다.

## 7. 팀원이 만든 함수를 다른 팀원이 쓰는 방법

현재 `analysis/members/member_01~06/`에는 README, `__init__.py`, `practice.py`가 있습니다. **실제 `data_loader.py`는 아직 만들지 않았습니다.** 통계표와 컬럼을 선정한 다음 재사용 가치가 있는 로더만 만듭니다.

예를 들어 M1이 실제 표를 선정한 뒤 아래 파일을 만들 수 있습니다.

~~~python
# 예시/추가 예정: analysis/members/member_01/data_loader.py
from pathlib import Path
from src.data import load_csv

def M1_company_size_employees(csv_path: str | Path):
    """M1이 선정한 기업 규모·종사자 수 CSV를 읽습니다."""
    return load_csv(csv_path, dtype="string", keep_default_na=False)
~~~

M2 등 다른 팀원은 다음과 같이 가져옵니다.

~~~python
from analysis.members.member_01.data_loader import M1_company_size_employees

company_size = M1_company_size_employees(
    "data/processed/01_structure/company_size.csv"
)
~~~

이 방식이 동작하도록 `analysis/__init__.py`, `analysis/members/__init__.py`, `analysis/members/member_01/__init__.py`를 준비했습니다. 함수명은 합의한 `M1_파일특징` 형태로 작성하고, 입력·출력·단위·결측 처리 방식을 docstring과 주석으로 설명합니다.

## 8. 실제 실행 순서(Windows)

~~~powershell
# PC 최초 설치
.\\scripts\\setup.bat

# 처음 데이터 작업을 시작할 때
.\\.venv\\Scripts\\python.exe scripts\\setup_data_workspace.py init

# 데이터가 쌓인 뒤 현황 확인
.\\.venv\\Scripts\\python.exe scripts\\setup_data_workspace.py status

# 필요한 경우 원본 CSV를 새 UTF-8 파일로 변환
.\\.venv\\Scripts\\python.exe scripts\\convert_csv.py --input data/original/01_structure/source.csv --output data/processed/01_structure/source.csv

# 기본 진입점 9개 점검
.\\.venv\\Scripts\\python.exe scripts\\run_all.py --mode starter

# Dashboard 실행
.\\.venv\\Scripts\\python.exe -m streamlit run dashboard/app.py
~~~

원본 파일을 변환 결과로 덮어쓰지 않습니다. 실제 분석은 본인 `analysis/NN_domain/analysis.py`에서 수행합니다.
