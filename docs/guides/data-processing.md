# CSV 처리와 분석

## UTF-8 변환
```powershell
python scripts/convert_csv.py --input data/original/01_structure/source.csv --output data/processed/01_structure/source.csv
```
기본값은 UTF-8 BOM과 CP949를 순서대로 시도합니다. 결과 파일이 이미 있으면 덮어쓰지 않습니다.

## Python 분석
`src.data.load_csv()`로 CSV를 읽고 본인 `analysis/NN_domain/analysis.py`에서 전처리·EDA·통계를 수행합니다.

## 데이터 병합
`src.data.safe_merge()`는 Join Key 누락·결측과 지정 cardinality를 검사합니다. 코드 검사가 통과해도 모집단·기간·산업분류·단위·분모가 다르면 결합하면 안 됩니다.
