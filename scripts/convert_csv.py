"""Convert one downloaded CSV to UTF-8 in the processed folder without overwriting."""
import argparse
from pathlib import Path

from src.config import ROOT
from src.data import load_csv


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Path to the downloaded original CSV")
    parser.add_argument("--output", required=True, help="New path under data/processed/")
    parser.add_argument("--encoding", default=None, help="Optional source encoding; default auto tries UTF-8 then CP949")
    args = parser.parse_args()

    source = Path(args.input).resolve()
    output = Path(args.output).resolve()
    processed_root = (ROOT / "data" / "processed").resolve()

    if not source.is_file():
        raise FileNotFoundError(f"Input CSV not found: {source}")
    if not output.is_relative_to(processed_root):
        raise ValueError("Output must be inside data/processed/")
    if output.exists():
        raise FileExistsError(f"Output already exists; choose a new filename: {output}")

    frame = load_csv(source, encoding=args.encoding, dtype="string", keep_default_na=False)
    if frame.empty:
        raise ValueError("Input CSV contains no data rows")

    output.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(output, index=False, encoding="utf-8-sig")
    print(f"Saved {len(frame):,} rows × {len(frame.columns):,} columns: {output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
