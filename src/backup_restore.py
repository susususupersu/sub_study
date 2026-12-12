"""Safe local backup/restore for approved CSV data and project metadata.

Raw source data and private candidates are excluded by default. Archives are
unencrypted and must remain in an appropriately protected local location.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import tempfile
from datetime import datetime, timezone
import zipfile

SCHEMA_VERSION = 1
ROOT = Path(__file__).resolve().parents[1]
MANIFEST_FIELDS = {
    "dataset_id", "path", "downloaded_at", "sha256", "source_url", "release_version"
}
CATALOG_FIELDS = {"dataset_id", "source_url", "status", "usage_rights"}
APPROVED_RIGHTS = {"redistribution_allowed", "approved_for_publication"}
SECRET_NAMES = {".env", ".env.local", ".env.production", "credentials.json"}
SECRET_SUFFIXES = {".pem", ".key", ".p12", ".pfx"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_relative_path(value: str) -> PurePosixPath:
    if not value or "\\" in value:
        raise ValueError(f"Archive paths must be non-empty POSIX paths: {value!r}")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        raise ValueError(f"Unsafe relative path: {value!r}")
    if path.parts and ":" in path.parts[0]:
        raise ValueError(f"Drive-qualified path is not allowed: {value!r}")
    return path


def _outside_root(path: str | Path, root: Path, label: str) -> Path:
    resolved = Path(path).expanduser().resolve()
    if resolved == root or root in resolved.parents:
        raise ValueError(f"{label} must be outside the repository root: {resolved}")
    return resolved


def _read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError(f"CSV header is missing: {path}")
        return list(reader.fieldnames), list(reader)


def csv_profile(data: bytes, path: str) -> dict:
    decode_error = None
    for encoding in ("utf-8-sig", "cp949"):
        try:
            text = io.TextIOWrapper(io.BytesIO(data), encoding=encoding, newline="")
            reader = csv.reader(text)
            header = next(reader, None)
            if not header or any(not column.strip() for column in header):
                raise ValueError(f"CSV header is empty or contains blank columns: {path}")
            if len(set(header)) != len(header):
                raise ValueError(f"CSV contains duplicate column names: {path}")
            rows = 0
            for row in reader:
                if not row:
                    continue
                if len(row) != len(header):
                    raise ValueError(
                        f"CSV row width mismatch in {path}: expected {len(header)}, got {len(row)}"
                    )
                rows += 1
            return {"encoding": encoding, "rows": rows, "columns": header}
        except UnicodeDecodeError as exc:
            decode_error = exc
    raise ValueError(f"CSV must be UTF-8-SIG or CP949: {path}") from decode_error


def _is_secret(path: Path) -> bool:
    return (
        path.name.lower() in SECRET_NAMES
        or path.suffix.lower() in SECRET_SUFFIXES
        or path.name.lower().endswith(".secret")
    )


def _walk_files(directory: Path):
    if not directory.exists():
        return
    if directory.is_symlink():
        raise ValueError(f"Symbolic-link directories are not allowed in backups: {directory}")
    for current, dirs, files in os.walk(directory):
        current_path = Path(current)
        for dirname in list(dirs):
            candidate = current_path / dirname
            if candidate.is_symlink():
                raise ValueError(f"Symbolic-link directories are not allowed: {candidate}")
        for filename in files:
            path = current_path / filename
            if path.is_symlink():
                raise ValueError(f"Symbolic-link files are not allowed: {path}")
            if _is_secret(path):
                raise ValueError(f"Secret-like file blocks backup: {path}")
            yield path


def _approved_processed_files(root: Path) -> list[Path]:
    catalog_path = root / "data" / "metadata" / "catalog.csv"
    manifest_path = root / "data" / "metadata" / "manifest.csv"
    if not catalog_path.is_file() or not manifest_path.is_file():
        raise ValueError("catalog.csv and manifest.csv are required for reviewed data backup")

    catalog_fields, catalog_rows = _read_csv(catalog_path)
    manifest_fields, manifest_rows = _read_csv(manifest_path)
    if not CATALOG_FIELDS.issubset(catalog_fields):
        raise ValueError(f"Catalog is missing fields: {sorted(CATALOG_FIELDS - set(catalog_fields))}")
    if not MANIFEST_FIELDS.issubset(manifest_fields):
        raise ValueError(
            f"Manifest is missing fields: {sorted(MANIFEST_FIELDS - set(manifest_fields))}"
        )

    catalog_by_id: dict[str, dict[str, str]] = {}
    for row in catalog_rows:
        dataset_id = (row.get("dataset_id") or "").strip()
        if not dataset_id:
            continue
        if dataset_id in catalog_by_id:
            raise ValueError(f"Duplicate catalog dataset_id: {dataset_id}")
        catalog_by_id[dataset_id] = row

    seen_ids: set[str] = set()
    seen_paths: set[str] = set()
    processed_root = (root / "data" / "processed").resolve()
    selected: list[Path] = []

    for row in manifest_rows:
        dataset_id = (row.get("dataset_id") or "").strip()
        relative_text = (row.get("path") or "").strip()
        required_values = [
            dataset_id,
            relative_text,
            (row.get("downloaded_at") or "").strip(),
            (row.get("sha256") or "").strip(),
            (row.get("source_url") or "").strip(),
            (row.get("release_version") or "").strip(),
        ]
        if not all(required_values):
            raise ValueError("Manifest row contains blank required fields")
        if dataset_id in seen_ids or relative_text in seen_paths:
            raise ValueError(f"Duplicate manifest dataset_id or path: {dataset_id}")
        seen_ids.add(dataset_id)
        seen_paths.add(relative_text)

        relative = safe_relative_path(relative_text)
        if len(relative.parts) < 3 or relative.parts[:2] != ("data", "processed"):
            raise ValueError(f"Manifest path must be inside data/processed: {relative_text}")
        if relative.suffix.lower() != ".csv":
            raise ValueError(f"Reviewed dataset must be a CSV file: {relative_text}")

        csv_path = (root / Path(*relative.parts)).resolve()
        if not csv_path.is_relative_to(processed_root) or not csv_path.is_file():
            raise ValueError(f"Manifest CSV is missing or outside data/processed: {relative_text}")

        catalog = catalog_by_id.get(dataset_id)
        if catalog is None:
            raise ValueError(f"Manifest dataset is not in catalog: {dataset_id}")
        if (catalog.get("status") or "").strip() != "approved_for_analysis":
            raise ValueError(f"Dataset is not approved_for_analysis: {dataset_id}")
        if (catalog.get("usage_rights") or "").strip() not in APPROVED_RIGHTS:
            raise ValueError(f"Dataset redistribution/usage rights are not approved: {dataset_id}")
        if (catalog.get("source_url") or "").strip() != (row.get("source_url") or "").strip():
            raise ValueError(f"Manifest/catalog source_url mismatch: {dataset_id}")

        csv_bytes = csv_path.read_bytes()
        digest = sha256_bytes(csv_bytes)
        if digest != (row.get("sha256") or "").strip():
            raise ValueError(f"Manifest SHA256 mismatch: {relative_text}")
        profile = csv_profile(csv_bytes, relative_text)

        evidence_path = csv_path.with_suffix(".json")
        if not evidence_path.is_file():
            raise ValueError(f"Reviewed CSV evidence JSON is missing: {evidence_path}")
        try:
            evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError(f"Invalid evidence JSON: {evidence_path}") from exc
        if (
            evidence.get("dataset_id") != dataset_id
            or evidence.get("status") != "candidate_requires_review"
            or evidence.get("output_sha256") != digest
            or evidence.get("rows") != profile["rows"]
        ):
            raise ValueError(f"CSV/evidence identity, status, hash, or row count mismatch: {dataset_id}")

        selected.extend([csv_path, evidence_path])

    return selected


def _file_record(root: Path, path: Path) -> tuple[str, bytes, dict]:
    resolved = path.resolve()
    if not resolved.is_relative_to(root):
        raise ValueError(f"Backup file escapes repository root: {path}")
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Backup source must be a regular file: {path}")
    relative = path.relative_to(root).as_posix()
    safe_relative_path(relative)
    data = path.read_bytes()
    record = {
        "path": relative,
        "size_bytes": len(data),
        "sha256": sha256_bytes(data),
    }
    if path.suffix.lower() == ".csv" and not relative.startswith("data/original/"):
        record["csv"] = csv_profile(data, relative)
    return relative, data, record


def create_backup(
    root: str | Path,
    archive: str | Path,
    *,
    include_raw: bool = False,
    include_candidates: bool = False,
) -> dict:
    root_path = Path(root).expanduser().resolve()
    if not root_path.is_dir():
        raise NotADirectoryError(root_path)
    archive_path = _outside_root(archive, root_path, "Archive path")
    if archive_path.exists():
        raise FileExistsError(f"Refusing to overwrite existing archive: {archive_path}")
    if archive_path.suffix.lower() != ".zip":
        raise ValueError("Backup archive must use the .zip extension")

    selected: dict[str, Path] = {}

    def add(path: Path) -> None:
        relative = path.relative_to(root_path).as_posix()
        if relative in selected:
            return
        selected[relative] = path

    for directory in ("data/metadata", "data/reference"):
        base = root_path / directory
        for path in _walk_files(base) or []:
            add(path)

    original = root_path / "data" / "original"
    original_files = list(_walk_files(original) or [])
    if include_raw:
        for path in original_files:
            add(path)
    else:
        for path in original_files:
            if path.name.lower() == "readme.md":
                add(path)

    processed = root_path / "data" / "processed"
    for path in _walk_files(processed) or []:
        if path.name.lower() == "readme.md":
            add(path)
    for path in _approved_processed_files(root_path):
        add(path)

    candidates = root_path / ".work" / "candidates"
    candidate_files = list(_walk_files(candidates) or []) if include_candidates else []
    for path in candidate_files:
        add(path)

    contains_raw_data = include_raw and any(path.name.lower() != "readme.md" for path in original_files)
    contains_private_candidates = bool(candidate_files)
    records = []
    archive_path.parent.mkdir(parents=True, exist_ok=True)
    temp_fd, temp_name = tempfile.mkstemp(
        prefix=f".{archive_path.stem}-", suffix=".tmp", dir=archive_path.parent
    )
    os.close(temp_fd)
    temp_path = Path(temp_name)

    try:
        with zipfile.ZipFile(temp_path, "w", compression=zipfile.ZIP_DEFLATED) as bundle:
            for relative, path in sorted(selected.items()):
                name, data, record = _file_record(root_path, path)
                bundle.writestr(name, data)
                records.append(record)

            backup_manifest = {
                "schema_version": SCHEMA_VERSION,
                "created_at": datetime.now(timezone.utc).isoformat(),
                "source_root_name": root_path.name,
                "file_count": len(records),
                "files": records,
                "include_raw_requested": bool(include_raw),
                "contains_raw_data": contains_raw_data,
                "contains_private_candidates": contains_private_candidates,
                "local_only": True,
                "encrypted": False,
                "warning": (
                    "This ZIP is not encrypted. Keep it in a protected local location; "
                    "do not commit or publish it."
                ),
            }
            bundle.writestr(
                "backup_manifest.json",
                json.dumps(backup_manifest, ensure_ascii=False, indent=2).encode("utf-8"),
            )

        verify_backup(root_path, temp_path, require_outside_root=False)
        if archive_path.exists():
            raise FileExistsError(f"Refusing to overwrite existing archive: {archive_path}")
        os.replace(temp_path, archive_path)
    except BaseException:
        temp_path.unlink(missing_ok=True)
        raise

    return {
        "archive": str(archive_path),
        "file_count": len(records),
        "approved_processed_csv_count": len(
            [item for item in records if item["path"].startswith("data/processed/") and item["path"].endswith(".csv")]
        ),
        "contains_raw_data": contains_raw_data,
        "contains_private_candidates": contains_private_candidates,
        "local_only": True,
        "encrypted": False,
    }


def verify_backup(
    root: str | Path,
    archive: str | Path,
    *,
    require_outside_root: bool = True,
) -> dict:
    root_path = Path(root).expanduser().resolve()
    archive_path = (
        _outside_root(archive, root_path, "Archive path")
        if require_outside_root
        else Path(archive).expanduser().resolve()
    )
    if not archive_path.is_file():
        raise FileNotFoundError(archive_path)

    with zipfile.ZipFile(archive_path, "r") as bundle:
        if bundle.testzip() is not None:
            raise ValueError("ZIP CRC verification failed")
        infos = bundle.infolist()
        names = [info.filename for info in infos]
        if len(names) != len(set(names)):
            raise ValueError("ZIP contains duplicate archive paths")
        for info in infos:
            safe_relative_path(info.filename)
            mode = (info.external_attr >> 16) & 0xFFFF
            if stat.S_ISLNK(mode):
                raise ValueError(f"ZIP symbolic links are not allowed: {info.filename}")

        if "backup_manifest.json" not in names:
            raise ValueError("backup_manifest.json is missing")
        try:
            manifest = json.loads(bundle.read("backup_manifest.json").decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError("backup_manifest.json is invalid") from exc
        if manifest.get("schema_version") != SCHEMA_VERSION:
            raise ValueError("Unsupported backup manifest schema version")
        if not manifest.get("local_only") or manifest.get("encrypted") is not False:
            raise ValueError("Backup safety metadata is invalid")

        entries = manifest.get("files")
        if not isinstance(entries, list) or manifest.get("file_count") != len(entries):
            raise ValueError("Backup file manifest count is inconsistent")

        expected_names = {"backup_manifest.json"}
        seen = set()
        for entry in entries:
            relative = safe_relative_path(entry.get("path", ""))
            name = relative.as_posix()
            if name in seen or name == "backup_manifest.json":
                raise ValueError(f"Duplicate or reserved backup path: {name}")
            seen.add(name)
            expected_names.add(name)
            if name not in names:
                raise ValueError(f"Backup file is missing: {name}")
            data = bundle.read(name)
            if len(data) != entry.get("size_bytes") or sha256_bytes(data) != entry.get("sha256"):
                raise ValueError(f"Backup checksum or size mismatch: {name}")
            if name.lower().endswith(".csv") and not name.startswith("data/original/"):
                actual_profile = csv_profile(data, name)
                if actual_profile != entry.get("csv"):
                    raise ValueError(f"Backup CSV row count/schema mismatch: {name}")

        if set(names) != expected_names:
            unexpected = sorted(set(names) - expected_names)
            raise ValueError(f"ZIP contains unlisted files: {unexpected}")

    return {
        "archive": str(archive_path),
        "file_count": manifest["file_count"],
        "contains_raw_data": manifest.get("contains_raw_data", False),
        "contains_private_candidates": manifest.get("contains_private_candidates", False),
        "local_only": True,
        "encrypted": False,
        "verified": True,
    }


def restore_backup(root: str | Path, archive: str | Path, destination: str | Path) -> dict:
    root_path = Path(root).expanduser().resolve()
    archive_path = _outside_root(archive, root_path, "Archive path")
    destination_path = _outside_root(destination, root_path, "Restore destination")
    if destination_path.exists():
        raise FileExistsError(f"Refusing to overwrite restore destination: {destination_path}")

    verification = verify_backup(root_path, archive_path)
    destination_path.parent.mkdir(parents=True, exist_ok=True)
    temp_dir = Path(tempfile.mkdtemp(prefix=f".{destination_path.name}-restore-", dir=destination_path.parent))

    try:
        with zipfile.ZipFile(archive_path, "r") as bundle:
            manifest = json.loads(bundle.read("backup_manifest.json").decode("utf-8"))
            for entry in manifest["files"]:
                relative = safe_relative_path(entry["path"])
                target = temp_dir.joinpath(*relative.parts)
                if not target.resolve().is_relative_to(temp_dir.resolve()):
                    raise ValueError(f"Restore path escapes destination: {entry['path']}")
                target.parent.mkdir(parents=True, exist_ok=True)
                data = bundle.read(relative.as_posix())
                target.write_bytes(data)

                if len(data) != entry["size_bytes"] or sha256_bytes(data) != entry["sha256"]:
                    raise ValueError(f"Restored file checksum mismatch: {entry['path']}")
                if "csv" in entry and csv_profile(data, entry["path"]) != entry["csv"]:
                    raise ValueError(f"Restored CSV schema/row count mismatch: {entry['path']}")

        if destination_path.exists():
            raise FileExistsError(f"Refusing to overwrite restore destination: {destination_path}")
        os.replace(temp_dir, destination_path)
    except BaseException:
        shutil.rmtree(temp_dir, ignore_errors=True)
        raise

    return {
        "archive": str(archive_path),
        "destination": str(destination_path),
        "file_count": verification["file_count"],
        "verified": True,
        "source_repository_modified": False,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Create, verify, and restore safe local CSV/Python data backups."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    create = subparsers.add_parser("create", help="Create a new backup ZIP.")
    create.add_argument("--root", default=str(ROOT))
    create.add_argument("--archive", required=True)
    create.add_argument("--include-raw", action="store_true")
    create.add_argument("--include-candidates", action="store_true")

    verify = subparsers.add_parser("verify", help="Verify hashes, CSV rows, and schemas.")
    verify.add_argument("--root", default=str(ROOT))
    verify.add_argument("--archive", required=True)

    restore = subparsers.add_parser("restore", help="Restore to a new, empty destination.")
    restore.add_argument("--root", default=str(ROOT))
    restore.add_argument("--archive", required=True)
    restore.add_argument("--destination", required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "create":
        result = create_backup(
            args.root,
            args.archive,
            include_raw=args.include_raw,
            include_candidates=args.include_candidates,
        )
    elif args.command == "verify":
        result = verify_backup(args.root, args.archive)
    else:
        result = restore_backup(args.root, args.archive, args.destination)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
