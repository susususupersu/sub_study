"""Create a mapped candidate only; never overwrite source or existing candidate."""
import argparse
import json
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.config import ROOT
from src.data import standardize
from src.data import read_source, reshape_annual
from src.data import require_lf_cells, sha256_file


def _project_relative(path, label):
    resolved = Path(path).resolve()
    try:
        return resolved.relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        raise ValueError(
            f"{label} must be stored inside the project root for reproducible provenance"
        ) from None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--mapping", required=True)
    parser.add_argument("--output-name", required=True)
    args = parser.parse_args()

    source = Path(args.input).resolve()
    mapping_path = Path(args.mapping).resolve()
    source_relative = _project_relative(source, "Original source")
    mapping_relative = _project_relative(mapping_path, "Mapping")
    config = yaml.safe_load(mapping_path.read_text(encoding="utf-8"))
    if not isinstance(config, dict) or not isinstance(config.get("constants"), dict):
        raise ValueError("Mapping must be a YAML object with a constants object")
    dataset_id = str(config.get("dataset_id", "")).strip()
    table_id = str(config["constants"].get("table_id", "")).strip()
    if not dataset_id or not table_id:
        raise ValueError("Mapping must declare canonical dataset_id and source table_id separately")
    if dataset_id == "TEST_ONLY":
        if table_id != "TEST_ONLY":
            raise ValueError("Synthetic TEST_ONLY mapping must use TEST_ONLY for both IDs")
    elif dataset_id.count(":") != 1 or not all(dataset_id.split(":", 1)) or dataset_id.rsplit(":", 1)[1] != table_id:
        raise ValueError("dataset_id must be canonical org_id:table_id and end with the mapped KOSIS table_id")
    if not args.output_name.endswith(".csv") or Path(args.output_name).name != args.output_name:
        raise ValueError("Output must be a plain CSV filename")
    output = ROOT / ".work/candidates" / args.output_name
    evidence = output.with_suffix(".json")
    if output.exists() or evidence.exists():
        raise FileExistsError("Existing candidate must be preserved; choose a new version")
    before = sha256_file(source)
    mapping_hash = sha256_file(mapping_path)
    layout = config.get("layout", "flat")
    if layout == "flat":
        frame = read_source(
            source, config["encoding"], config.get("header_rows", 1), config.get("delimiter", ",")
        )
    elif layout == "annual_wide":
        frame = read_source(
            source,
            config["encoding"],
            config.get("header_rows", 1),
            config.get("delimiter", ","),
        )
        frame = reshape_annual(frame, config["id_columns"], config["year_columns"])
    else:
        raise ValueError("Unknown layout; review the source")
    result = standardize(
        frame, config["mapping"], config["constants"], config["missing_codes"]
    )
    if sha256_file(source) != before or sha256_file(mapping_path) != mapping_hash:
        raise RuntimeError("Source or mapping changed during processing")
    require_lf_cells(result.itertuples(index=False, name=None))
    output.parent.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        with output.open("x", encoding="utf-8", newline="") as file:
            created.append(output)
            result.to_csv(file, index=False, lineterminator="\n")
        evidence_data = {
            "dataset_id": dataset_id,
            "source_path": source_relative,
            "source_filename": source.name,
            "source_sha256": before,
            "mapping_path": mapping_relative,
            "mapping_sha256": mapping_hash,
            "output_sha256": sha256_file(output),
            "rows": len(result),
            "status": "candidate_requires_review",
        }
        with evidence.open("x", encoding="utf-8") as file:
            created.append(evidence)
            json.dump(evidence_data, file, ensure_ascii=False, indent=2)
    except BaseException:
        # Preserve pre-existing files; only unlink paths successfully created above.
        for path in created:
            if path.is_file():
                path.unlink()
        raise
    print("Candidate generated; source, mapping, metadata and values require human review.")


if __name__ == "__main__":
    main()
