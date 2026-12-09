"""Run only with a confirmed target subtree ID and personal KOSIS key."""
import argparse
import csv
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.collection.catalog import inventory
from src.common.paths import ROOT

def main():
    """확인된 KOSIS 분류 ID를 수집해 새 후보 CSV로 저장합니다."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--root-id", required=True, help="Verified KOSIS target list ID")
    parser.add_argument("--confirm-scope", action="store_true", required=True)
    args = parser.parse_args()
    # 수집 결과는 표 목록 후보일 뿐, 단위·모집단·권리 검수가 끝난 자료가 아닙니다.
    rows = inventory(args.root_id)
    template = ROOT / "data/metadata/catalog.csv"
    with template.open(encoding="utf-8") as f:
        fields = next(csv.reader(f))
    output = ROOT / "data/interim/catalog_candidate.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    # 'x' 모드는 같은 이름의 파일이 있으면 덮어쓰지 않고 실패합니다.
    with output.open("x", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} distinct table IDs listed; human metadata and completeness review required.")
    print("Candidate saved:", output.relative_to(ROOT))

if __name__ == "__main__":
    main()
