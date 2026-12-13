from src.config import ROOT
import re


def read_utf8(path):
    """Read repository text deterministically on Windows and Unix."""
    return path.read_text(encoding="utf-8")


def test_agent_policy_and_references():
    policy = read_utf8(ROOT / "AGENTS.md")
    for part in ("main 직접 push", "원본 덮어쓰기 금지", "SHA256", "동료 리뷰", "합성과 실제", "스킬"):
        assert part in policy
    assert "AGENTS.md" in read_utf8(ROOT / ".github/copilot-instructions.md")


def test_no_synthetic_demo_in_user_facing_paths():
    assert not (ROOT / "notebooks/00_synthetic_practice.ipynb").exists()
    common = read_utf8(ROOT / "dashboard/components/common.py")
    assert "합성 데이터로 화면 기능 실습" not in common
    assert "synthetic_flat.csv" not in common


def test_active_doc_links():
    for path in ROOT.rglob("*.md"):
        if any(part in path.parts for part in ("archive", ".venv", ".pytest_cache", ".work")):
            continue
        for link in re.findall(r"\]\(([^)]+)\)", read_utf8(path)):
            if link.startswith(("http:", "https:", "#", "mailto:")):
                continue
            dest = link.split("#")[0]
            assert not dest or (path.parent / dest).exists(), (path, dest)


def test_tracking_workflow_manual_read_only():
    workflow = read_utf8(ROOT / ".github/workflows/bootstrap-tracking.yml")
    assert "workflow_dispatch:" in workflow and "issues: read" in workflow
    assert "push:" not in workflow and "--dry-run" in workflow


def _snapshot_fixture(tmp_path):
    import subprocess
    from scripts.verify_snapshot import REQUIRED

    root = tmp_path / "repository"
    root.mkdir()
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=root)
    git("init", "-q")
    git("config", "--local", "core.autocrlf", "true")
    files = REQUIRED | {f".github/skills/skill{i}/SKILL.md" for i in range(15)}
    for name in files:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"test source\n")
    (root / ".gitattributes").write_bytes(b"* text=auto\n*.bat text eol=crlf\n")
    git("add", ".")
    git("-c", "user.name=Snapshot Test", "-c", "user.email=snapshot@example.invalid",
        "-c", "commit.gpgsign=false", "commit", "-qm", "fixture")
    return root, git


def test_snapshot_matches_committed_blobs_and_preserves_previous_output(tmp_path):
    import hashlib
    import json
    import zipfile
    import pytest
    from scripts.verify_snapshot import create_snapshot, verify

    root, git = _snapshot_fixture(tmp_path)
    # Uncommitted working-tree edits must not leak into a source snapshot.
    (root / "README.md").write_bytes(b"local change\r\n")
    before = git("status", "--porcelain")
    out = tmp_path / "snapshot"
    report = create_snapshot(root, out)
    archive = out / "sub_study_starter.zip"
    raw = archive.read_bytes()
    assert report["source_bytes"] == "exact_git_blobs"
    assert report["commit"] == git("rev-parse", "HEAD").decode().strip()
    assert report == json.loads((out / "snapshot_manifest.json").read_text(encoding="utf-8"))
    with zipfile.ZipFile(archive) as z:
        for name in z.namelist():
            blob = git("show", "HEAD:" + name)
            assert z.read(name) == blob
            assert report["files"][name] == hashlib.sha256(blob).hexdigest()
    assert verify(archive)["files"] == report["files"]
    assert git("status", "--porcelain") == before
    with pytest.raises(FileExistsError):
        create_snapshot(root, out)
    assert archive.read_bytes() == raw
    with pytest.raises(ValueError, match="outside"):
        create_snapshot(root, root / "snapshot")


def test_snapshot_rejects_tracked_private_file_before_publication(tmp_path):
    import pytest
    from scripts.verify_snapshot import create_snapshot

    root, git = _snapshot_fixture(tmp_path)
    (root / ".env").write_bytes(b"fixture-only\n")
    git("add", ".env")
    git("-c", "user.name=Snapshot Test", "-c", "user.email=snapshot@example.invalid",
        "-c", "commit.gpgsign=false", "commit", "-qm", "private fixture")
    out = tmp_path / "snapshot"
    with pytest.raises(ValueError, match="Local or secret-bearing"):
        create_snapshot(root, out)
    assert not (out / "sub_study_starter.zip").exists()
    assert not (out / "snapshot_manifest.json").exists()
