"""Report catalog metadata completeness without changing source records."""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "metadata" / "catalog.csv"

REVIEW_FIELDS = (
    "domain",
    "owner",
    "population",
    "survey_type",
    "dimensions",
    "unit",
    "downloaded_at",
    "usage_rights",
    "merge_group",
)
UNRESOLVED_VALUES = {"", "unknown", "미확정", "pending", "individual_rights_pending"}


def read_catalog(path=CATALOG):
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def summarize_catalog(rows):
    rows = list(rows)
    ids = [row.get("table_id", "").strip() for row in rows]
    duplicate_ids = sorted(
        table_id for table_id, count in Counter(ids).items()
        if table_id and count > 1
    )
    coverage = {}
    for field in REVIEW_FIELDS:
        resolved = sum(
            str(row.get(field, "")).strip().lower() not in UNRESOLVED_VALUES
            for row in rows
        )
        coverage[field] = {
            "resolved": resolved,
            "unresolved": len(rows) - resolved,
        }
    statuses = dict(sorted(Counter(
        str(row.get("status", "")).strip() or "(blank)" for row in rows
    ).items()))
    return {
        "row_count": len(rows),
        "unique_table_ids": len({value for value in ids if value}),
        "blank_table_ids": sum(not value for value in ids),
        "duplicate_table_ids": duplicate_ids,
        "coverage": coverage,
        "statuses": statuses,
    }


def render_report(summary):
    lines = [
        "# Catalog metadata completeness",
        "",
        f"- Rows: {summary['row_count']}",
        f"- Unique table IDs: {summary['unique_table_ids']}",
        f"- Blank table IDs: {summary['blank_table_ids']}",
        f"- Duplicate table IDs: {len(summary['duplicate_table_ids'])}",
        "",
        "| Review field | Resolved | Unresolved |",
        "|---|---:|---:|",
    ]
    for field, counts in summary["coverage"].items():
        lines.append(
            f"| {field} | {counts['resolved']} | {counts['unresolved']} |"
        )
    lines.extend(["", "## Catalog status", "", "| Status | Rows |", "|---|---:|"])
    for status, count in summary["statuses"].items():
        lines.append(f"| {status} | {count} |")
    if summary["duplicate_table_ids"]:
        lines.extend(["", "## Duplicate table IDs", ""])
        lines.extend(f"- {value}" for value in summary["duplicate_table_ids"])
    lines.extend([
        "",
        "This report measures catalog-field completion only. It does not verify",
        "official definitions, units, populations, source values, or reuse rights.",
        "No catalog records are modified.",
    ])
    return "\n".join(lines)


def main():
    summary = summarize_catalog(read_catalog())
    print(render_report(summary))
    if summary["blank_table_ids"] or summary["duplicate_table_ids"]:
        raise SystemExit("Catalog identity integrity check failed.")


if __name__ == "__main__":
    main()
