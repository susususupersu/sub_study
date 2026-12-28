import csv
from collections import Counter
from pathlib import Path

# 1. 원본 CSV 폴더 찾기
project_root = Path(__file__).resolve().parents[2]
data_dir = project_root / "data" / "original" / "M5_market" / "csv_xlsx"
csv_files = sorted(data_dir.glob("*/*.csv"))

# 2. 폴더별 파일 개수 확인
folder_counts = Counter(path.parent.name for path in csv_files)

print(f"전체 CSV 파일: {len(csv_files)}개")
print("\n=== 폴더별 파일 개수 ===")
for folder, count in sorted(folder_counts.items()):
    print(f"{folder}: {count}개")

# 3. 각 파일의 기본 구조와 값 표기 확인
print("\n=== 파일별 기초 점검 ===")

for csv_path in csv_files:
    with csv_path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.reader(file))

    if not rows:
        print(f"{csv_path.name}: 빈 파일")
        continue

    column_counts = {len(row) for row in rows}
    years = sorted({
        value.strip()
        for value in rows[0]
        if len(value.strip()) == 4 and value.strip().isdigit()
    })

    # 앞의 두 행은 연도와 항목명을 담고 있으므로 값 점검에서 제외합니다.
    # 파일에 따라 추가 항목행이 있을 수 있어 아직 '분석 데이터 행'으로 확정하지 않습니다.
    value_cells = [
        cell.strip()
        for row in rows[2:]
        for cell in row[2:]
    ]

    blank_count = sum(value == "" for value in value_cells)
    dash_count = sum(value == "-" for value in value_cells)
    zero_count = sum(value in {"0", "0.0"} for value in value_cells)

    print(f"\n파일: {csv_path.relative_to(data_dir)}")
    print(f"연도: {', '.join(years) if years else '확인 필요'}")
    print(f"전체 행: {len(rows)}, 행별 열 개수: {sorted(column_counts)}")
    print(f"빈칸: {blank_count}, '-' 표시: {dash_count}, 0 표시: {zero_count}")
    print(f"항목 예시: {rows[1][:6] if len(rows) > 1 else []}")