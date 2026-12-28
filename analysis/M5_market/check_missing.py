import csv
from pathlib import Path

project_root = Path(__file__).resolve().parents[2]
data_dir = project_root / "data/original/M5_market/csv_xlsx"

total_blank = 0
total_dash = 0

for csv_path in sorted(data_dir.glob("*/*.csv")):
    with csv_path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.reader(file))

    blank_positions = []
    dash_positions = []

    # 첫 두 행은 연도와 항목명입니다. 3행부터 모든 열을 검사합니다.
    for row_number, row in enumerate(rows[2:], start=3):
        for column_number, cell in enumerate(row, start=1):
            value = cell.strip()

            if value == "":
                blank_positions.append((row_number, column_number))
            elif value == "-":
                dash_positions.append((row_number, column_number))

    total_blank += len(blank_positions)
    total_dash += len(dash_positions)

    if blank_positions or dash_positions:
        print(f"\n{csv_path.relative_to(data_dir)}")
        print(f"빈칸: {len(blank_positions)}개, '-': {len(dash_positions)}개")
        print(f"'-' 위치 예시: {dash_positions[:5]}")

print(f"\n전체 빈칸: {total_blank}개")
print(f"전체 '-' 표시: {total_dash}개")