# 초보자용 코드 읽기·import 사용 안내

## 공통 콘솔 함수
`src.console.ensure_console_encoding()`은 현재 콘솔 인코딩이 한국어를 출력할 수 없는 경우에만 UTF-8로 바꿉니다. `scripts/setup_data_workspace.py`와 `src/analysis.py`가 함께 사용합니다.

~~~python
from src.console import ensure_console_encoding

ensure_console_encoding()
print("기업구조 분석 시작")
~~~

## 공통 데이터 함수
~~~python
from src.data import load_csv, safe_merge
from src.config import ROOT

csv_path = ROOT / "data" / "processed" / "01_structure" / "company.csv"
frame = load_csv(csv_path, dtype="string", keep_default_na=False)
~~~

