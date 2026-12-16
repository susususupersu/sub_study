"""Explicitly mapped flat CSV only; KOSIS multi-header layouts require a reviewed adapter."""
import csv
import hashlib
from decimal import Decimal, InvalidOperation
from pathlib import Path
import re

import pandas as pd

KEY = ["table_id", "year", "population_code", "classification_version", "grain",
       "dimension_key", "metric_code", "unit"]
FIELDS = KEY + ["value", "missing_reason"]

def standardize(frame, mapping, constants, missing_codes):
    if set(mapping) & set(constants):
        raise ValueError("A field cannot be mapped and constant")
    if set(mapping) | set(constants) != set(KEY + ["value"]):
        raise ValueError("Map or supply each required field explicitly")
    if "value" not in mapping or "year" not in mapping:
        raise ValueError("Year and value must come from source columns")
    if not set(mapping.values()) <= set(frame.columns):
        raise ValueError("Mapped source columns absent")
    if frame.empty:
        raise ValueError("Empty source")
    out = pd.DataFrame(index=frame.index)
    for field in KEY + ["value"]:
        if field in mapping:
            out[field] = frame[mapping[field]].astype("string").str.strip()
        else:
            if constants[field] is None:
                raise ValueError("Null metadata constant")
            out[field] = str(constants[field]).strip()
    for field in KEY:
        if out[field].isna().any() or out[field].eq("").any():
            raise ValueError(f"Blank key: {field}")
    if not out["year"].str.fullmatch(r"[0-9]{4}").all():
        raise ValueError("Year must be a four-digit annual observation")
    out["year"] = out["year"].astype(int)
    if not out["year"].between(2015, 2100).all():
        raise ValueError("Year outside configured project scope")
    def parse(raw):
        if pd.isna(raw):
            raw = ""
        if raw in missing_codes:
            reason = missing_codes[raw]
            if not isinstance(reason, str) or not reason.strip():
                raise ValueError("Missing value requires documented reason")
            return None, reason
        if not re.fullmatch(r"[+-]?(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\.[0-9]+)?", raw):
            raise ValueError("Unexpected numeric token; review source-specific rules")
        try:
            return Decimal(raw.replace(",", "")), None
        except InvalidOperation:
            raise ValueError("Invalid numeric token") from None
    pairs = [parse(v) for v in out["value"]]
    out["value"] = [v for v, _ in pairs]
    out["missing_reason"] = [r for _, r in pairs]
    validate_observations(out)
    return out[FIELDS].reset_index(drop=True)

def validate_observations(frame):
    if set(FIELDS) - set(frame.columns):
        raise ValueError("Required fields absent")
    if frame.empty or frame[KEY].isna().any().any() or frame.duplicated(KEY).any():
        raise ValueError("Empty data, null key or duplicate observation")
    if frame[KEY].astype("string").apply(lambda x: x.str.strip().eq("")).any().any():
        raise ValueError("Blank observation key")
    missing = frame["value"].isna()
    reason = frame["missing_reason"].astype("string").fillna("").str.strip().ne("")
    if not missing.eq(reason).all():
        raise ValueError("A missing value needs a reason; a number cannot have a missing reason")
    for value in frame.loc[~missing, "value"]:
        try:
            if not Decimal(str(value)).is_finite():
                raise ValueError("Non-finite value")
        except InvalidOperation:
            raise ValueError("Invalid numeric value") from None


def require_lf_cells(rows):
    """Reject embedded CR before LF CSV serialization; never change cell contents."""
    for row in rows:
        cells = row.values() if isinstance(row, dict) else row
        if any(isinstance(value, str) and "\r" in value for value in cells):
            raise ValueError("CSV cell contains CR; review and explicitly normalize the field to LF")


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

MERGE_REGISTRY_FIELDS = (
    "left_table", "right_table", "keys", "population_match", "grain_match",
    "classification_match", "unit_review", "denominator_review", "cardinality",
    "status", "reviewer", "reason",
)
SUPPORTED_CARDINALITIES = frozenset({"one_to_one", "one_to_many", "many_to_one"})


def approved_merge_rows(registry, approved_dataset_ids=None):
    """Return only complete, human-approved, non-ambiguous merge records."""
    missing = set(MERGE_REGISTRY_FIELDS) - set(registry.columns)
    if missing:
        raise ValueError(f"Merge registry columns missing: {', '.join(sorted(missing))}")
    frame = registry.copy()
    for column in MERGE_REGISTRY_FIELDS:
        frame[column] = frame[column].astype("string").fillna("").str.strip()
    approved = frame["status"].str.lower().eq("approved")
    selected = frame.loc[approved].copy()
    if selected.empty:
        return selected
    evidence_fields = [field for field in MERGE_REGISTRY_FIELDS if field not in {"status", "cardinality", "left_table", "right_table", "keys"}]
    if selected[evidence_fields].eq("").any().any():
        raise ValueError("Approved merge record has incomplete review evidence")
    if selected[["left_table", "right_table", "keys"]].eq("").any().any():
        raise ValueError("Approved merge record has an incomplete identity or key")
    if selected["left_table"].eq(selected["right_table"]).any():
        raise ValueError("A merge cannot join a table to itself")
    if not selected["cardinality"].isin(SUPPORTED_CARDINALITIES).all():
        raise ValueError("Unsupported or unsafe merge cardinality")
    parsed_keys = selected["keys"].map(lambda value: [part.strip() for part in value.split(";")])
    if parsed_keys.map(lambda values: not values or any(not value for value in values) or len(set(values)) != len(values)).any():
        raise ValueError("Approved merge record has invalid or duplicate keys")
    selected["_parsed_keys"] = parsed_keys
    if selected.duplicated(["left_table", "right_table", "keys"]).any():
        raise ValueError("Duplicate approved merge registry record")
    if approved_dataset_ids is not None:
        known = set(approved_dataset_ids)
        unknown = ~selected["left_table"].isin(known) | ~selected["right_table"].isin(known)
        if unknown.any():
            raise ValueError("Approved merge references a table outside the approved catalogue")
    return selected


def checked_merge(left, right, keys, approved=False, registry_path=None,
                  left_table=None, right_table=None):
    """Merge only when a matching, complete registry approval exists."""
    if not approved:
        raise ValueError("Human approval and merge_registry evidence are required")
    if not isinstance(keys, (list, tuple)) or not keys or len(set(keys)) != len(keys):
        raise ValueError("Specify a non-empty list of distinct join keys")
    if not left_table or not right_table or left_table == right_table:
        raise ValueError("Distinct canonical left_table and right_table IDs are required")
    if "_merge" in left.columns or "_merge" in right.columns:
        raise ValueError("Reserved merge indicator column already exists")
    for frame in (left, right):
        missing = set(keys) - set(frame.columns)
        if missing:
            raise ValueError(f"Join key columns missing: {', '.join(sorted(missing))}")
        if frame[list(keys)].isna().any().any():
            raise ValueError("Join keys cannot contain null values")
    if registry_path is None:
        from src.config import ROOT
        registry_path = ROOT / "data/metadata/merge_registry.csv"
    registry = pd.read_csv(registry_path, dtype="string", keep_default_na=False)
    rows = approved_merge_rows(registry, {left_table, right_table})
    match = rows.loc[
        rows["left_table"].eq(left_table)
        & rows["right_table"].eq(right_table)
        & rows["keys"].eq(";".join(keys))
    ]
    if len(match) != 1:
        raise ValueError("No unique approved merge_registry record matches this pair and key")
    cardinality = match.iloc[0]["cardinality"]
    return left.merge(right, on=list(keys), how="outer", validate=cardinality, indicator=True)



"""Explicit annual-column adapter. No guessing of headers, units or classification."""

def read_source(path, encoding, header_rows=1, delimiter=","):
    if type(header_rows) is not int or not 1 <= header_rows <= 5:
        raise ValueError("Specify 1-5 verified header rows")
    if delimiter not in (",", "\t", ";"):
        raise ValueError("Unsupported delimiter")
    with Path(path).open(encoding=encoding, newline="") as file:
        reader = csv.reader(file, delimiter=delimiter)
        headers = [next(reader, None) for _ in range(header_rows)]
        if any(h is None for h in headers):
            raise ValueError("Missing header rows")
        width = len(headers[0])
        if not width or any(len(h) != width for h in headers):
            raise ValueError("Unequal header widths")
        names = [" | ".join(row[i].strip() for row in headers) for i in range(width)]
        if any(not n.replace("|", "").strip() for n in names) or len(set(names)) != width:
            raise ValueError("Blank or duplicate headers; review explicit source mapping")
        rows = []
        for row in reader:
            if len(row) != width:
                raise ValueError("Unequal data row width; review original export")
            rows.append(row)
    return pd.DataFrame(rows, columns=names, dtype="string")

def reshape_annual(frame, id_columns, year_columns):
    if not id_columns or not year_columns:
        raise ValueError("Explicit identifier and annual columns required")
    if len(set(id_columns)) != len(id_columns) or set(id_columns) & set(year_columns):
        raise ValueError("Identifier and year columns must be distinct")
    if {"__year", "__value"} & set(frame.columns):
        raise ValueError("Reserved adapter column")
    if set(frame.columns) != set(id_columns) | set(year_columns):
        raise ValueError("Unmapped source column; do not silently discard data")
    years = [str(y) for y in year_columns.values()]
    if len(set(years)) != len(years) or any(not y.isdigit() or len(y) != 4 for y in years):
        raise ValueError("Require distinct four-digit annual column mappings")
    melted = frame.melt(id_vars=id_columns, value_vars=list(year_columns),
                        var_name="__year", value_name="__value")
    melted["__year"] = melted["__year"].map({k:str(v) for k,v in year_columns.items()})
    return melted


"""Result contract: keep incompatible series separate rather than joining blindly."""

def combine_observations(frames):
    if not frames:
        raise ValueError("At least one validated result required")
    for frame in frames:
        validate_observations(frame)
    out = pd.concat([f[FIELDS] for f in frames], ignore_index=True)
    validate_observations(out)
    return out.sort_values(KEY).reset_index(drop=True)


def load_csv(path, encoding=None, dtype=None, keep_default_na=True):
    """Read CSV; auto-detect UTF-8 BOM or CP949 unless an encoding is supplied."""
    source = Path(path)
    if not source.is_file():
        raise FileNotFoundError(source)
    options = {"dtype": dtype, "keep_default_na": keep_default_na}
    if encoding:
        return pd.read_csv(source, encoding=encoding, **options)
    last_error = None
    for candidate in ("utf-8-sig", "cp949"):
        try:
            return pd.read_csv(source, encoding=candidate, **options)
        except UnicodeDecodeError as exc:
            last_error = exc
    raise UnicodeError(
        f"Could not decode {source.name}; specify the source encoding explicitly."
    ) from last_error


def safe_merge(left, right, on, how="inner", validate="one_to_one"):
    """Merge frames with explicit non-null keys and checked cardinality."""
    keys = [on] if isinstance(on, str) else list(on)
    allowed = {"one_to_one", "one_to_many", "many_to_one"}
    if not keys or len(set(keys)) != len(keys):
        raise ValueError("Specify distinct join keys.")
    if validate not in allowed:
        raise ValueError("Choose one_to_one, one_to_many or many_to_one.")
    if how not in {"inner", "left", "right", "outer"}:
        raise ValueError("Unsupported merge type.")
    for frame in (left, right):
        missing = set(keys) - set(frame.columns)
        if missing:
            raise ValueError(f"Join keys missing: {', '.join(sorted(missing))}")
        if frame[keys].isna().any().any():
            raise ValueError("Join keys cannot contain null values.")
    return left.merge(right, on=keys, how=how, validate=validate)
