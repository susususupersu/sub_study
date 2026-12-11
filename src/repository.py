"""Review-gated CSV publication and read-only lookup."""
from decimal import Decimal, InvalidOperation
from hashlib import sha256
import json
from pathlib import Path
import re

import pandas as pd
from urllib.parse import parse_qs, urlparse

from src.config import ROOT
from src.data import FIELDS, sha256_file, validate_observations

def read_candidate(csv_path, evidence_path, expected_dataset_id=None, expected_table_id=None):
    csv_path = Path(csv_path)
    evidence = json.loads(Path(evidence_path).read_text(encoding="utf-8"))
    if not evidence.get("dataset_id") or evidence.get("status") != "candidate_requires_review":
        raise ValueError("Candidate evidence identity or status is missing")
    if expected_dataset_id is not None and evidence.get("dataset_id") != expected_dataset_id:
        raise ValueError("Candidate dataset_id does not match the approved catalogue")
    if evidence.get("output_sha256") != sha256_file(csv_path):
        raise ValueError("Candidate checksum mismatch")
    frame = pd.read_csv(csv_path, dtype="string", keep_default_na=False, encoding="utf-8")
    if list(frame.columns) != FIELDS or len(frame) != evidence.get("rows"):
        raise ValueError("Candidate schema or row count mismatch")
    if not frame["year"].str.fullmatch(r"[0-9]{4}").all():
        raise ValueError("Invalid year")
    frame["year"] = frame["year"].astype(int)
    if not frame["year"].between(2015, 2100).all():
        raise ValueError("Year out of scope")
    try:
        frame["value"] = [None if v == "" else Decimal(v) for v in frame["value"]]
    except InvalidOperation:
        raise ValueError("Invalid candidate numeric value") from None
    frame["missing_reason"] = [v or None for v in frame["missing_reason"]]
    validate_observations(frame)
    if expected_table_id is not None and set(frame["table_id"]) != {expected_table_id}:
        raise ValueError("Candidate KOSIS table_id does not match the approved catalogue")
    return frame

"""Read-only local preview restricted to catalog rows with explicit approval."""

SERIES = ["table_id", "population_code", "classification_version", "grain",
          "dimension_key", "metric_code", "unit"]

APPROVED_USAGE_RIGHTS = frozenset({"redistribution_allowed", "approved_for_publication"})
DOMAIN_CODES = frozenset({"structure", "management", "finance", "employment", "innovation", "market"})
APPROVAL_FIELDS = frozenset(
    {
        "dataset_id",
        "org_id",
        "table_id",
        "table_name",
        "source_url",
        "domain",
        "status",
        "population",
        "survey_type",
        "start_year",
        "end_year",
        "dimensions",
        "unit",
        "usage_rights",
    }
)


def _is_matching_kosis_url(row):
    parsed = urlparse(row["source_url"])
    query = parse_qs(parsed.query)
    return (
        parsed.scheme == "https"
        and parsed.hostname == "kosis.kr"
        and parsed.path == "/statHtml/statHtml.do"
        and query.get("orgId") == [row["org_id"]]
        and query.get("tblId") == [row["table_id"]]
    )


def approved_catalog(path=None, domain=None):
    """Return only rows whose metadata, rights, source identity and status pass review."""
    source = Path(path) if path is not None else ROOT / "data/metadata/catalog.csv"
    frame = pd.read_csv(source, dtype="string", keep_default_na=False)
    missing = APPROVAL_FIELDS - set(frame.columns)
    if missing:
        raise ValueError(f"Incomplete catalog schema: {', '.join(sorted(missing))}")

    if domain is not None and domain not in DOMAIN_CODES:
        raise ValueError(f"Unknown domain filter: {domain}")

    for column in APPROVAL_FIELDS:
        frame[column] = frame[column].astype("string").fillna("").str.strip()

    frame = frame.loc[frame["status"].eq("approved_for_analysis")].copy()
    if domain is not None:
        frame = frame.loc[frame["domain"].eq(domain)].copy()
    if frame.empty:
        return frame

    if frame[list(APPROVAL_FIELDS)].apply(lambda column: column.eq("")).any().any():
        raise ValueError("Approved catalog rows contain blank required metadata")
    if frame["dataset_id"].duplicated().any():
        raise ValueError("Duplicate approved dataset_id")
    if not frame["domain"].isin(DOMAIN_CODES).all():
        raise ValueError("Approved catalog contains an unknown domain code")
    if not frame["usage_rights"].isin(APPROVED_USAGE_RIGHTS).all():
        raise ValueError("Analysis approval requires an approved usage_rights value")
    if not (frame["dataset_id"] == frame["org_id"] + ":" + frame["table_id"]).all():
        raise ValueError("Canonical dataset_id mismatch")
    if not frame.apply(_is_matching_kosis_url, axis=1).all():
        raise ValueError("KOSIS source URL does not match org_id and table_id")

    years = frame[["start_year", "end_year"]].apply(
        lambda column: pd.to_numeric(column, errors="coerce")
    )
    if years.isna().any().any():
        raise ValueError("Approved catalog contains invalid year coverage")
    if (
        (years["start_year"] < 2015)
        | (years["end_year"] > 2100)
        | (years["start_year"] > years["end_year"])
    ).any():
        raise ValueError("Approved catalog year coverage is outside project scope")

    return frame


def series_keys(frame):
    if frame.empty:
        return []
    return list(frame[SERIES].drop_duplicates().itertuples(index=False, name=None))

def select_series(frame, key):
    if len(key) != len(SERIES):
        raise ValueError("Complete series key required")
    mask = pd.Series(True,index=frame.index)
    for col, val in zip(SERIES, key):
        mask &= frame[col].eq(val)
    result = frame.loc[mask].sort_values("year").copy()
    if result["year"].duplicated().any():
        raise ValueError("Series has duplicate years")
    return result

def _approved_row(approved, dataset_id):
    rows = approved.loc[approved["dataset_id"] == dataset_id]
    if dataset_id == "TEST_ONLY" or len(rows) != 1:
        raise ValueError("Table is not in approved catalog")
    row = rows.iloc[0]
    if row.get("status") != "approved_for_analysis" or row.get("usage_rights") not in APPROVED_USAGE_RIGHTS:
        raise ValueError("Human review and publication rights required")
    return row

def query_table(root, approved, table_id):
    root = Path(root).resolve()
    _approved_row(approved, table_id)
    row = _approved_row(approved_catalog(root / "data/metadata/catalog.csv"), table_id)
    folder = root / "data/processed"
    manifest = pd.read_csv(root / "data/metadata/manifest.csv", dtype=str, keep_default_na=False)
    matches = manifest.loc[manifest.dataset_id == table_id]
    if len(matches) != 1:
        raise ValueError("Exactly one reviewed manifest entry required")
    m = matches.iloc[0]
    path = (root / m.path).resolve()
    if not path.is_relative_to(folder.resolve()) or path.suffix != ".csv" or m.source_url != row.source_url:
        raise ValueError("Invalid reviewed path or source")
    if sha256_file(path) != m.sha256:
        raise ValueError("Manifest checksum mismatch")
    frame = read_candidate(
        path, path.with_suffix(".json"),
        expected_dataset_id=table_id,
        expected_table_id=row["table_id"],
    )
    if len(frame) > 50000 or not frame.year.between(int(row.start_year), int(row.end_year)).all():
        raise ValueError("Preview exceeds limit or contains out-of-range years")
    return frame

def verify_provenance(root, evidence_path, dataset_id):
    evidence = json.loads(Path(evidence_path).read_text(encoding="utf-8"))
    if evidence.get("dataset_id") != dataset_id or evidence.get("status") != "candidate_requires_review":
        raise ValueError("Candidate provenance identity/status mismatch")
    for key in ("source", "mapping"):
        path = (root / evidence[key+"_path"]).resolve()
        if not path.is_relative_to(root) or sha256_file(path) != evidence[key+"_sha256"]:
            raise ValueError("Candidate provenance checksum mismatch")
    return evidence

def publish_candidate(root, csv_path, evidence_path, dataset_id, approved=False):
    if not approved:
        raise ValueError("Candidate requires human review")
    root = Path(root).resolve()
    row = _approved_row(approved_catalog(root / "data/metadata/catalog.csv"), dataset_id)
    verify_provenance(root, evidence_path, dataset_id)
    frame = read_candidate(
        csv_path, evidence_path,
        expected_dataset_id=dataset_id,
        expected_table_id=row["table_id"],
    )
    if not frame.year.between(int(row.start_year), int(row.end_year)).all():
        raise ValueError("Candidate years do not match approved source metadata")
    if not re.fullmatch(r"[A-Za-z0-9_:-]+", dataset_id):
        raise ValueError("Invalid dataset ID")
    digest = sha256_file(csv_path)
    dest = root / "data/processed" / (sha256(dataset_id.encode()).hexdigest()[:16]+"-"+digest+".csv")
    if not dest.resolve().is_relative_to((root/"data/processed").resolve()):
        raise ValueError("Invalid path")
    dest.parent.mkdir(parents=True, exist_ok=True)
    ev = dest.with_suffix(".json")
    if dest.exists() or ev.exists():
        if dest.exists() and ev.exists() and sha256_file(dest)==digest:
            read_candidate(dest, ev)
            if ev.read_bytes() != Path(evidence_path).read_bytes():
                raise ValueError("Conflicting review evidence")
            return dest
        raise FileExistsError("Partial or conflicting publication")
    created=[]
    try:
        for target, source in [(dest,csv_path),(ev,evidence_path)]:
            with target.open("xb") as f:
                created.append(target)
                f.write(Path(source).read_bytes())
        read_candidate(dest,ev)
    except BaseException:
        for target in created:
            target.unlink()
        raise
    # Manifest must be reviewed and added separately; until then lookup fails closed.
    return dest
