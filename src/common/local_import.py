"""Review-gated local PostgreSQL import. No update/delete or shared DB writes."""
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path

import pandas as pd
from sqlalchemy import text

from src.common.paths import ROOT
from src.common.reviewed_query import approved_catalog
from src.preprocessing.standardize import KEY, FIELDS, validate_observations
from src.preprocessing.validation import sha256_file


def _evidence_file(relative_path, label):
    if not isinstance(relative_path, str) or not relative_path.strip():
        raise ValueError(f"Candidate evidence is missing {label} path")
    target = (ROOT / relative_path).resolve()
    try:
        target.relative_to(ROOT.resolve())
    except ValueError:
        raise ValueError(f"Candidate {label} must remain inside the project root") from None
    if not target.is_file():
        raise ValueError(f"Candidate {label} file is missing")
    return target


def read_candidate(csv_path, evidence_path):
    csv_path = Path(csv_path)
    evidence = json.loads(Path(evidence_path).read_text(encoding="utf-8"))
    required_evidence = {
        "dataset_id",
        "source_path",
        "source_sha256",
        "mapping_path",
        "mapping_sha256",
        "output_sha256",
        "rows",
        "status",
    }
    if required_evidence - set(evidence):
        raise ValueError("Candidate evidence is incomplete")
    if evidence["status"] != "candidate_requires_review":
        raise ValueError("Candidate evidence status is not review-pending")
    if evidence["output_sha256"] != sha256_file(csv_path):
        raise ValueError("Candidate checksum mismatch")

    source_file = _evidence_file(evidence["source_path"], "source")
    mapping_file = _evidence_file(evidence["mapping_path"], "mapping")
    if evidence["source_sha256"] != sha256_file(source_file):
        raise ValueError("Original source checksum mismatch")
    if evidence["mapping_sha256"] != sha256_file(mapping_file):
        raise ValueError("Mapping checksum mismatch")

    frame = pd.read_csv(csv_path, dtype="string", keep_default_na=False, encoding="utf-8")
    if list(frame.columns) != FIELDS or len(frame) != evidence.get("rows"):
        raise ValueError("Candidate schema or row count mismatch")
    if not frame["year"].str.fullmatch(r"[0-9]{4}").all():
        raise ValueError("Invalid year")
    frame["year"] = frame["year"].astype(int)
    if not frame["year"].between(2015, 2100).all():
        raise ValueError("Year out of scope")
    try:
        frame["value"] = [None if value == "" else Decimal(value) for value in frame["value"]]
    except InvalidOperation:
        raise ValueError("Invalid candidate numeric value") from None
    frame["missing_reason"] = [value or None for value in frame["missing_reason"]]
    if set(frame["table_id"].astype(str)) != {str(evidence["dataset_id"])}:
        raise ValueError("Candidate dataset_id does not match evidence")
    validate_observations(frame)
    return frame


def _validate_source_approval(source, catalog_path=None, allow_synthetic=False):
    required = {"table_id", "table_name", "source_url"}
    if required - set(source) or any(not str(source[key]).strip() for key in required):
        raise ValueError("Source table identity is incomplete")

    if allow_synthetic:
        synthetic_id = source["table_id"] == "TEST_ONLY" or source["table_id"].startswith(
            "CI_SYNTHETIC:"
        )
        if (
            not synthetic_id
            or "synthetic" not in source["table_name"].lower()
            or source["source_url"] != "https://example.invalid"
        ):
            raise ValueError("Synthetic bypass is restricted to isolated CI fixture identities")
        return

    catalog = approved_catalog(path=catalog_path)
    match = catalog.loc[catalog["dataset_id"].eq(source["table_id"])]
    if len(match) != 1:
        raise ValueError(
            "Source table is not approved for analysis with verified usage rights"
        )
    row = match.iloc[0]
    if source["table_name"] != row["table_name"] or source["source_url"] != row["source_url"]:
        raise ValueError("Source metadata differs from the approved catalog")


def import_local(db, frame, source, approved=False, catalog_path=None, allow_synthetic=False):
    if not approved:
        raise ValueError("Candidate requires human review")
    if (
        db.url.get_backend_name() != "postgresql"
        or db.url.host not in ("localhost", "127.0.0.1", "::1")
        or db.url.database != "mid_enterprise_dev"
    ):
        raise ValueError("Only local mid_enterprise_dev is allowed")
    validate_observations(frame)
    if set(frame["table_id"].astype(str)) != {source.get("table_id")}:
        raise ValueError("Source metadata and candidate must identify the same canonical dataset_id")
    _validate_source_approval(source, catalog_path, allow_synthetic)

    # Existing values are never overwritten. Conflicts cause a transaction rollback.
    fields = ", ".join(FIELDS)
    keys = ", ".join(KEY)
    binds = ", ".join(":" + column for column in FIELDS)
    predicate = " AND ".join(column + " = :" + column for column in KEY)
    with db.begin() as conn:
        conn.execute(
            text(
                "INSERT INTO meta.source_table (table_id,table_name,source_url) "
                "VALUES (:table_id,:table_name,:source_url) ON CONFLICT DO NOTHING"
            ),
            source,
        )
        current = conn.execute(
            text("SELECT table_name,source_url FROM meta.source_table WHERE table_id=:table_id"),
            source,
        ).one()
        if tuple(current) != (source["table_name"], source["source_url"]):
            raise ValueError("Source metadata conflict; review rather than overwrite")
        inserted = 0
        for row in frame[FIELDS].to_dict("records"):
            row = {key: None if pd.isna(value) else value for key, value in row.items()}
            inserted += conn.execute(
                text(
                    f"INSERT INTO core.observation ({fields}) VALUES ({binds}) "
                    f"ON CONFLICT ({keys}) DO NOTHING"
                ),
                row,
            ).rowcount
            actual = conn.execute(
                text(
                    f"SELECT value, missing_reason FROM core.observation WHERE {predicate}"
                ),
                row,
            ).one()
            if tuple(actual) != (row["value"], row["missing_reason"]):
                raise ValueError("Existing observation differs; transaction rolled back")
    return inserted
