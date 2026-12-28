import csv
from pathlib import Path

# 이 파일의 위치를 기준으로 프로젝트의 원본 데이터 폴더를 찾습니다.
project_root = Path(__file__).resolve().parents[2]
data_dir = project_root / "data" / "original" / "M5_market" / "csv_xlsx"

for csv_path in sorted(data_dir.glob("*/*.csv")):
    # 원본은 읽기만 합니다. KOSIS 표의 첫 두 줄도 그대로 확인합니다.
    with csv_path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.reader(file))

    column_count = max((len(row) for row in rows), default=0)

    print(f"\n폴더: {csv_path.parent.name}")
    print(f"파일: {csv_path.name}")
    print(f"전체 행: {len(rows)}, 최대 열: {column_count}")
    print(f"첫째 줄: {rows[0][:8] if rows else []}")
    print(f"둘째 줄: {rows[1][:8] if len(rows) > 1 else []}")
    print(f"셋째 줄: {rows[2][:8] if len(rows) > 2 else []}")

    