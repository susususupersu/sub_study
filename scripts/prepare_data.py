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
    """명시적 매핑 파일을 이용해 새 전처리 후보와 검수 증빙을 만듭니다."""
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
    # 처리 전 원본 해시를 저장해 작업 도중 원본이 바뀌지 않았는지 확인합니다.
    before = sha256_file(source)
    layout = config.get("layout", "flat")
    # flat은 한 행이 한 관측값인 일반 CSV, annual_wide는 연도가 여러 열인 형태입니다.
    if layout == "flat":
        frame = pd.read_csv(source, encoding=config["encoding"], dtype="string", keep_default_na=False)
    elif layout == "annual_wide":
        frame = read_source(source, config["encoding"], config.get("header_rows", 1),
                            config.get("delimiter", ","))
        frame = reshape_annual(frame, config["id_columns"], config["year_columns"])
    else:
        raise ValueError("Unknown layout; review the source")
    # 원본 열을 추측하지 않고 YAML에 명시된 매핑/상수/결측 코드를 적용합니다.
    result = standardize(frame, config["mapping"], config["constants"], config["missing_codes"])
    if sha256_file(source) != before:
        raise RuntimeError("Source changed during processing")
    output.parent.mkdir(parents=True, exist_ok=True)
    # 신규 파일만 생성하도록 x 모드를 사용합니다. 기존 후보를 덮어쓰지 않습니다.
    with output.open("x", encoding="utf-8", newline="") as f:
        result.to_csv(f, index=False)
    # 결과 파일의 해시·행 수·원본/매핑 해시를 남겨 나중에 재현할 수 있게 합니다.
    with evidence.open("x", encoding="utf-8") as f:
        json.dump({"source_filename": source.name, "source_sha256": before,
                   "mapping_sha256": sha256_file(args.mapping), "output_sha256": sha256_file(output),
                   "rows": len(result), "status": "candidate_requires_review"}, f, ensure_ascii=False, indent=2)
    print("Candidate generated; reviewer must verify official metadata and mapping.")

if __name__ == "__main__":
    main()
