import csv
import hashlib
import json
from pathlib import Path
import zipfile

import pytest

from src.backup_restore import (
    create_backup,
    restore_backup,
    verify_backup,
)


def write_csv(path: Path, headers: list[str], rows: list[list[str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(headers)
        writer.writerows(rows)


def make_repo(tmp_path: Path) -> tuple[Path, bytes]:
    root = tmp_path / "repo"
    metadata = root / "data" / "metadata"
    original = root / "data" / "original"
    reference = root / "data" / "reference"
    processed = root / "data" / "processed"
    candidates = root / ".work" / "candidates"

    original.mkdir(parents=True)
    reference.mkdir(parents=True)
    processed.mkdir(parents=True)
    candidates.mkdir(parents=True)

    write_csv(
        metadata / "catalog.csv",
        ["dataset_id", "org_id", "table_id", "table_name", "source_url", "status", "usage_rights"],
        [[
            "115:T001", "115", "T001", "Test table",
            "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=T001",
            "approved_for_analysis", "redistribution_allowed",
        ]],
    )

    approved_bytes = (
        "table_id,year,population_code,value,missing_reason\n"
        "T001,2020,ALL,123,\n"
    ).encode("utf-8")
    approved_path = processed / "approved.csv"
    approved_path.write_bytes(approved_bytes)
    digest = hashlib.sha256(approved_bytes).hexdigest()

    evidence = {
        "dataset_id": "115:T001",
        "status": "candidate_requires_review",
        "output_sha256": digest,
        "rows": 1,
        "source_path": "data/original/raw.csv",
        "mapping_path": "data/reference/map.yaml",
    }
    (processed / "approved.json").write_text(
        json.dumps(evidence, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    write_csv(
        metadata / "manifest.csv",
        ["dataset_id", "path", "downloaded_at", "sha256", "source_url", "release_version"],
        [[
            "115:T001", "data/processed/approved.csv", "2026-12-11",
            digest, "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=T001", "1",
        ]],
    )
    write_csv(metadata / "dictionary.csv", ["table_id", "source_column", "standard_column"], [])
    (metadata / "domain_assignment_candidates.csv").write_text(
        "dataset_id,proposed_area,review_status\n115:DT_TEST,finance,candidate_requires_review\n",
        encoding="utf-8",
    )

    (original / "README.md").write_text("# Raw\n", encoding="utf-8")
    (original / "raw.csv").write_bytes("비공개,원본\n값,1\n".encode("cp949"))
    (reference / "map.yaml").write_text("dataset_id: 115:T001\n", encoding="utf-8")
    (processed / "README.md").write_text("# Processed\n", encoding="utf-8")
    write_csv(processed / "unreviewed.csv", ["value"], [["not approved"]])
    write_csv(candidates / "candidate.csv", ["value"], [["private candidate"]])
    return root, approved_bytes


def test_default_backup_contains_metadata_and_only_manifest_approved_processed_data(tmp_path):
    root, approved_bytes = make_repo(tmp_path)
    archive = tmp_path / "backup.zip"

    result = create_backup(root, archive)
    verified = verify_backup(root, archive)

    assert result["file_count"] == verified["file_count"]
    assert result["approved_processed_csv_count"] == 1
    assert result["contains_raw_data"] is False
    assert result["contains_private_candidates"] is False
    assert verified["verified"] is True

    with zipfile.ZipFile(archive) as bundle:
        names = set(bundle.namelist())
        assert "data/metadata/catalog.csv" in names
        assert "data/metadata/manifest.csv" in names
        assert "data/metadata/domain_assignment_candidates.csv" in names
        assert "data/processed/approved.csv" in names
        assert "data/processed/approved.json" in names
        assert "data/reference/map.yaml" in names
        assert "data/original/README.md" in names
        assert "data/original/raw.csv" not in names
        assert "data/processed/unreviewed.csv" not in names
        assert ".work/candidates/candidate.csv" not in names
        assert bundle.read("data/processed/approved.csv") == approved_bytes


def test_backup_can_include_raw_and_private_candidates_only_when_explicit(tmp_path):
    root, _ = make_repo(tmp_path)
    archive = tmp_path / "private-backup.zip"

    result = create_backup(root, archive, include_raw=True, include_candidates=True)

    assert result["contains_raw_data"] is True
    assert result["contains_private_candidates"] is True
    with zipfile.ZipFile(archive) as bundle:
        names = set(bundle.namelist())
        assert "data/original/raw.csv" in names
        assert bundle.read("data/original/raw.csv") == "비공개,원본\n값,1\n".encode("cp949")
        assert ".work/candidates/candidate.csv" in names


def test_restore_creates_new_folder_and_verifies_hash_rows_and_schema(tmp_path):
    root, approved_bytes = make_repo(tmp_path)
    archive = tmp_path / "backup.zip"
    destination = tmp_path / "restored"

    create_backup(root, archive)
    result = restore_backup(root, archive, destination)

    assert result["verified"] is True
    assert result["source_repository_modified"] is False
    assert (destination / "data" / "processed" / "approved.csv").read_bytes() == approved_bytes
    assert (destination / "data" / "metadata" / "catalog.csv").is_file()
    assert not (destination / "data" / "original" / "raw.csv").exists()
    assert (root / "data" / "original" / "raw.csv").is_file()


def test_manifest_cannot_publish_backup_for_unapproved_dataset(tmp_path):
    root, _ = make_repo(tmp_path)
    catalog = root / "data" / "metadata" / "catalog.csv"
    text = catalog.read_text(encoding="utf-8")
    catalog.write_text(text.replace("approved_for_analysis", "listed_metadata_pending"), encoding="utf-8")

    with pytest.raises(ValueError, match="not approved_for_analysis"):
        create_backup(root, tmp_path / "backup.zip")


def test_manifest_checksum_mismatch_blocks_backup(tmp_path):
    root, _ = make_repo(tmp_path)
    manifest = root / "data" / "metadata" / "manifest.csv"
    with manifest.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames
        rows = list(reader)
    rows[0]["sha256"] = "0" * 64
    with manifest.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)

    with pytest.raises(ValueError, match="SHA256 mismatch"):
        create_backup(root, tmp_path / "backup.zip")


def test_manifest_path_traversal_is_rejected(tmp_path):
    root, _ = make_repo(tmp_path)
    manifest = root / "data" / "metadata" / "manifest.csv"
    text = manifest.read_text(encoding="utf-8")
    manifest.write_text(text.replace("data/processed/approved.csv", "../outside.csv"), encoding="utf-8")

    with pytest.raises(ValueError, match="Unsafe relative path"):
        create_backup(root, tmp_path / "backup.zip")


def test_archive_tampering_is_detected(tmp_path):
    root, _ = make_repo(tmp_path)
    archive = tmp_path / "backup.zip"
    tampered = tmp_path / "tampered.zip"
    create_backup(root, archive)

    with zipfile.ZipFile(archive, "r") as source, zipfile.ZipFile(tampered, "w") as target:
        for name in source.namelist():
            data = source.read(name)
            if name == "data/processed/approved.csv":
                data += b"tampered\n"
            target.writestr(name, data)

    with pytest.raises(ValueError, match="checksum or size mismatch"):
        verify_backup(root, tampered)


def test_backup_and_restore_paths_must_be_outside_repository(tmp_path):
    root, _ = make_repo(tmp_path)

    with pytest.raises(ValueError, match="outside the repository root"):
        create_backup(root, root / "backup.zip")

    archive = tmp_path / "backup.zip"
    create_backup(root, archive)
    with pytest.raises(ValueError, match="outside the repository root"):
        restore_backup(root, archive, root / "restore")


def test_restore_refuses_to_overwrite_existing_directory(tmp_path):
    root, _ = make_repo(tmp_path)
    archive = tmp_path / "backup.zip"
    destination = tmp_path / "restored"
    destination.mkdir()
    create_backup(root, archive)

    with pytest.raises(FileExistsError, match="Refusing to overwrite"):
        restore_backup(root, archive, destination)


def test_empty_manifest_backs_up_metadata_without_inventing_data(tmp_path):
    root, _ = make_repo(tmp_path)
    manifest = root / "data" / "metadata" / "manifest.csv"
    write_csv(
        manifest,
        ["dataset_id", "path", "downloaded_at", "sha256", "source_url", "release_version"],
        [],
    )
    archive = tmp_path / "metadata-only.zip"

    result = create_backup(root, archive)

    assert result["approved_processed_csv_count"] == 0
    with zipfile.ZipFile(archive) as bundle:
        names = set(bundle.namelist())
        assert "data/metadata/catalog.csv" in names
        assert "data/processed/approved.csv" not in names


def test_unapproved_usage_rights_block_processed_backup(tmp_path):
    root, _ = make_repo(tmp_path)
    catalog = root / "data" / "metadata" / "catalog.csv"
    text = catalog.read_text(encoding="utf-8")
    catalog.write_text(text.replace("redistribution_allowed", "individual_rights_pending"), encoding="utf-8")

    with pytest.raises(ValueError, match="rights are not approved"):
        create_backup(root, tmp_path / "backup.zip")


def test_secret_like_files_block_backup(tmp_path):
    root, _ = make_repo(tmp_path)
    secret = root / "data" / "reference" / "credentials.json"
    secret.write_text('{"token":"not-a-real-token"}', encoding="utf-8")

    with pytest.raises(ValueError, match="Secret-like file blocks backup"):
        create_backup(root, tmp_path / "backup.zip")


def test_zip_path_traversal_is_rejected(tmp_path):
    root, _ = make_repo(tmp_path)
    archive = tmp_path / "malicious.zip"
    payload = b"x"
    manifest = {
        "schema_version": 1,
        "file_count": 1,
        "files": [{
            "path": "../escape.txt",
            "size_bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(),
        }],
        "local_only": True,
        "encrypted": False,
    }
    with zipfile.ZipFile(archive, "w") as bundle:
        bundle.writestr("backup_manifest.json", json.dumps(manifest))
        bundle.writestr("../escape.txt", payload)

    with pytest.raises(ValueError, match="Unsafe relative path"):
        verify_backup(root, archive)


def test_csv_schema_mismatch_blocks_backup(tmp_path):
    root, _ = make_repo(tmp_path)
    dictionary = root / "data" / "metadata" / "dictionary.csv"
    dictionary.write_text("table_id,source_column,standard_column\nT001,source_only\n", encoding="utf-8")

    with pytest.raises(ValueError, match="row width mismatch"):
        create_backup(root, tmp_path / "backup.zip")
