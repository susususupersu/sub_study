"""Create a mapped candidate only; never overwrite source or existing candidate."""
import argparse
import json
import sys
from pathlib import Path
import pandas as pd
import yaml
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.common.paths import ROOT
from src.preprocessing.standardize import standardize
from src.preprocessing.wide import read_source, reshape_annual
from src.preprocessing.validation import sha256_file

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--mapping", required=True)
    parser.add_argument("--output-name", required=True)
    args = parser.parse_args()
    source = Path(args.input).resolve()
    config = yaml.safe_load(Path(args.mapping).read_text(encoding="utf-8"))
    if not args.output_name.endswith(".csv") or Path(args.output_name).name != args.output_name:
        raise ValueError("Output must be a plain CSV filename")
    output = ROOT / "data/interim" / args.output_name
    evidence = output.with_suffix(".json")
    if output.exists() or evidence.exists():
        raise FileExistsError("Existing candidate must be preserved; choose a new version")
    before = sha256_file(source)
    layout = config.get("layout", "flat")
    if layout == "flat":
        frame = pd.read_csv(source, encoding=config["encoding"], dtype="string", keep_default_na=False)
    elif layout == "annual_wide":
        frame = read_source(source, config["encoding"], config.get("header_rows", 1),
                            config.get("delimiter", ","))
        frame = reshape_annual(frame, config["id_columns"], config["year_columns"])
    else:
        raise ValueError("Unknown layout; review the source")
    result = standardize(frame, config["mapping"], config["constants"], config["missing_codes"])
    if sha256_file(source) != before:
        raise RuntimeError("Source changed during processing")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8", newline="") as f:
        result.to_csv(f, index=False)
    with evidence.open("x", encoding="utf-8") as f:
        json.dump({"source_filename": source.name, "source_sha256": before,
                   "mapping_sha256": sha256_file(args.mapping), "output_sha256": sha256_file(output),
                   "rows": len(result), "status": "candidate_requires_review"}, f, ensure_ascii=False, indent=2)
    print("Candidate generated; reviewer must verify official metadata and mapping.")

if __name__ == "__main__":
    main()
