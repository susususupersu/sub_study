"""Create the six data folders and the minimal blank dataset register."""
import argparse
import csv
from pathlib import Path
import shutil
import sys

from src.config import ROOT
from src.team import load_team_config


def _ensure_console_encoding(stream=None):
    """Keep Korean status text printable on redirected Windows consoles."""
    stream = sys.stdout if stream is None else stream
    encoding = getattr(stream, "encoding", None)
    if not encoding:
        return
    try:
        "데이터".encode(encoding)
    except (LookupError, UnicodeEncodeError):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            reconfigure(encoding="utf-8")


def workspace_status(root=ROOT):
    project = Path(root)
    team = load_team_config(project / "config" / "team.json")
    areas = []
    for index, member in enumerate(team["members"], start=1):
        folder = f"{index:02}_{member['proposed_area']}"
        raw_dir = project / "data" / "original" / folder
        processed_dir = project / "data" / "processed" / folder
        areas.append({
            "member": f"M{index}",
            "job_function": member["job_function"],
            "raw_csvs": len(list(raw_dir.rglob("*.csv"))) if raw_dir.exists() else 0,
            "processed_csvs": len(list(processed_dir.rglob("*.csv"))) if processed_dir.exists() else 0,
        })

    register = project / "data" / "metadata" / "dataset_register.csv"
    metadata_rows = 0
    if register.is_file():
        with register.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            metadata_rows = sum(
                1 for row in reader if any((value or "").strip() for value in row.values())
            )

    return {
        "areas": areas,
        "raw_csvs": sum(item["raw_csvs"] for item in areas),
        "processed_csvs": sum(item["processed_csvs"] for item in areas),
        "metadata_rows": metadata_rows,
        "register_path": register,
    }


def initialize_data_workspace(root=ROOT):
    project = Path(root)
    team = load_team_config(project / "config" / "team.json")
    for index, member in enumerate(team["members"], start=1):
        folder = f"{index:02}_{member['proposed_area']}"
        (project / "data" / "original" / folder).mkdir(parents=True, exist_ok=True)
        (project / "data" / "processed" / folder).mkdir(parents=True, exist_ok=True)

    metadata_dir = project / "data" / "metadata"
    metadata_dir.mkdir(parents=True, exist_ok=True)
    template = metadata_dir / "dataset_register_template.csv"
    register = metadata_dir / "dataset_register.csv"
    if not template.is_file():
        raise FileNotFoundError(f"Metadata template not found: {template}")
    if not register.exists():
        shutil.copyfile(template, register)

    return workspace_status(project)


def print_status(report):
    _ensure_console_encoding()
    print("sub_study 데이터 작업공간")
    print(f"원본 CSV: {report['raw_csvs']}")
    print(f"정제 CSV: {report['processed_csvs']}")
    print(f"메타데이터 기록: {report['metadata_rows']}")
    for item in report["areas"]:
        print(
            f"- {item['member']} {item['job_function']}: "
            f"원본 {item['raw_csvs']} / 정제 {item['processed_csvs']}"
        )
    print(f"메타데이터 파일: {report['register_path']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", nargs="?", choices=("init", "status"), default="init")
    args = parser.parse_args()

    report = initialize_data_workspace() if args.command == "init" else workspace_status()
    print_status(report)


if __name__ == "__main__":
    main()
