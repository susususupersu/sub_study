"""Initialize and inspect the local six-role KOSIS CSV data workspace."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data_workspace import (  # noqa: E402
    create_mapping_template,
    initialize_data_workspace,
    inspect_source,
    refresh_acquisition_register,
    workspace_status,
)


def print_status(as_json=False):
    report = workspace_status(ROOT)
    if as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return
    print("sub_study DATA WORKSPACE")
    print(f"통계표 후보: {report['total_candidates']} / 고유 ID: {report['unique_dataset_ids']}")
    print(f"원본 CSV 확보: {report['raw_files_received']}")
    print(f"매핑 파일 생성: {report['mapping_templates_created']}")
    print(f"표준화 후보 CSV: {report['candidate_csvs_present']}")
    print(f"후보 CSV+증거 해시 일치: {report['valid_candidate_pairs']}")
    print(f"분석 승인 및 manifest 등록: {report['approved_datasets']}")
    currentness = report["currentness_review_counts"]
    print(
        "최신성 검수: "
        f"대기 {currentness['pending']} / 확인 {currentness['verified']} / "
        f"갱신 필요 {currentness['update_required']} / 확인 불가 {currentness['unavailable']} / "
        f"중단 {currentness['discontinued']}"
    )
    print("\n직무별 현황 (분류는 잠정 후보)")
    for item in report["areas"]:
        print(
            f"- {item['job_function']} ({item['proposed_area']}): "
            f"통계표 {item['table_candidates']}, 원본 {item['raw_files_received']}, "
            f"매핑 {item['mapping_templates_created']}, "
            f"후보 {item['valid_candidate_pairs']}, 승인 {item['approved_datasets']}"
        )
    print("\n실제 통계값은 생성하거나 수집하지 않았습니다.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("init", help="Create six role folders and the 137-table intake register")

    status_parser = subparsers.add_parser("status", help="Show live local data intake status")
    status_parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")

    refresh_parser = subparsers.add_parser(
        "refresh", help="Persist local file presence and hashes for an explicit scope"
    )
    refresh_scope = refresh_parser.add_mutually_exclusive_group(required=True)
    refresh_scope.add_argument("--dataset-id", help="One locally managed dataset ID")
    refresh_scope.add_argument(
        "--all-local", action="store_true",
        help="All datasets are managed on this PC; not for independent team PCs",
    )

    mapping_parser = subparsers.add_parser(
        "mapping-template", help="Create one unfilled mapping YAML for a selected table"
    )
    mapping_parser.add_argument("--dataset-id", required=True)

    inspect_parser = subparsers.add_parser(
        "inspect", help="Read-only preview of a downloaded raw CSV"
    )
    inspect_parser.add_argument("--dataset-id", required=True)
    inspect_parser.add_argument("--encoding", default="utf-8-sig")
    inspect_parser.add_argument("--delimiter", choices=[",", "tab", ";"], default=",")
    inspect_parser.add_argument("--header-rows", type=int, default=1)
    inspect_parser.add_argument("--sample-rows", type=int, default=5)

    args = parser.parse_args()

    if args.command == "init":
        result = initialize_data_workspace(ROOT)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif args.command == "status":
        print_status(args.json)
    elif args.command == "refresh":
        result = refresh_acquisition_register(ROOT, dataset_id=args.dataset_id, all_local=args.all_local)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif args.command == "mapping-template":
        path = create_mapping_template(args.dataset_id, root=ROOT)
        print(f"Mapping template created: {path.relative_to(ROOT).as_posix()}")
        print("The mapping contains placeholders and is not ready for prepare_data.py.")
    elif args.command == "inspect":
        delimiter = "\t" if args.delimiter == "tab" else args.delimiter
        result = inspect_source(
            args.dataset_id,
            root=ROOT,
            encoding=args.encoding,
            delimiter=delimiter,
            header_rows=args.header_rows,
            sample_rows=args.sample_rows,
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
