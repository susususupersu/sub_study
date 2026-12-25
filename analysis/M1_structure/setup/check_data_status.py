"""M1 원본·정제본·외부 비교 파일의 보유 상태를 읽기 전용으로 확인한다."""
from pathlib import Path
import sys

# M1의 전처리 명세와 같은 원본 파일명 및 경로를 사용한다.
M1_DIR = Path(__file__).resolve().parents[1]
if str(M1_DIR) not in sys.path:
    sys.path.insert(0, str(M1_DIR))
from preprocess import PROCESSED_DIR, RAW_DIR, ROOT, TABLES

REFERENCE_DIR = ROOT / "data" / "reference" / "M1_structure"
Q7_CONTEXT = ROOT / "outputs" / "M1_structure" / "tables" / "Q7_published_context_2024.csv"


def main():
    """Print the expected internal tables and the local Q7 file inventory."""
    for table in TABLES:
        # 원본 파일명에서 대응하는 정제 파일명을 구한다.
        raw = RAW_DIR / table["filename"]
        clean = PROCESSED_DIR / f"{raw.stem}_clean.csv"
        raw_status = "있음" if raw.is_file() else "없음"
        clean_status = "있음" if clean.is_file() else "없음"
        print(f'{table["table_id"]} · 원본 {raw_status} · 정제본 {clean_status} · {raw.name}')

    print(f"\nQ7 공표치 대조표: {'있음' if Q7_CONTEXT.is_file() else '없음'}")
    # 파일 존재 여부만 출력한다. 비교 가능 여부는 표의 메타데이터로 검증한다.
    external_files = sorted(
        path.relative_to(REFERENCE_DIR)
        for path in REFERENCE_DIR.rglob("*")
        if path.is_file() and path.suffix.lower() in {".csv", ".xls", ".xlsx"}
    )
    if external_files:
        print("외부 참고 폴더의 데이터 파일 · 표 ID, 모집단, 연도, 산업분류와 단위 확인 필요")
        for path in external_files:
            print(f"  {path}")
    else:
        print("외부 참고 폴더에 비교용 CSV·Excel 파일이 없습니다.")


if __name__ == "__main__":
    main()
