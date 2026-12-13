"""Build a clean source snapshot from exact Git blob bytes."""
import argparse
import hashlib
import io
import json
import stat
import subprocess
import tempfile
from pathlib import Path, PurePosixPath
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "README.md", "AGENTS.md", "requirements.txt", "scripts/setup.bat",
    "scripts/setup.sh", "scripts/run_all.py", "src/repository.py",
    "dashboard/app.py", "data/metadata/catalog.csv", "docs/qa.md",
    "docs/start-here.md", "docs/team-manual.md", "docs/repository-file-index.md",
    "docs/guides/clean-start-checklist.md",
}


def _validate_names(names):
    if len(names) != len(set(names)) or not REQUIRED <= set(names):
        raise ValueError("Duplicate or missing archive paths")
    if len({name.casefold() for name in names}) != len(names):
        raise ValueError("Case-insensitive archive path collision")
    for name in names:
        path = PurePosixPath(name)
        if (not name or path.is_absolute() or "\\" in name or ":" in name
                or any(p in {"", ".", ".."} for p in name.split("/"))):
            raise ValueError("Unsafe archive member")
        if any(p.lower() in {".git", ".venv", "__pycache__", ".env", "secrets.toml",
                             ".work", "credentials.json", ".pytest_cache", ".ruff_cache"}
               or (p.lower().startswith(".env.") and p != ".env.example")
               for p in path.parts):
            raise ValueError("Local or secret-bearing path")
        if path.suffix.lower() in {".dump", ".backup", ".log", ".pem", ".key", ".p12", ".pfx"}:
            raise ValueError("Local output or secret in archive")
        if name.startswith(("data/original/", "data/processed/", "outputs/")) and path.name != "README.md":
            raise ValueError("Unreviewed source or generated data in archive")
    if len([p for p in names if p.startswith(".github/skills/") and p.endswith("/SKILL.md")]) != 15:
        raise ValueError("Skill count mismatch")


def verify(archive):
    """Validate the archive structure and return SHA256 of each file."""
    with ZipFile(archive) as z:
        entries = z.infolist()
        names = [entry.filename for entry in entries if not entry.is_dir()]
        _validate_names(names)
        for entry in entries:
            if stat.S_ISLNK(entry.external_attr >> 16):
                raise ValueError("Symbolic link in archive")
        if z.testzip() is not None:
            raise ValueError("Archive CRC mismatch")
        return {
            "file_count": len(names),
            "sha256": hashlib.sha256(Path(archive).read_bytes()).hexdigest(),
            "files": {name: hashlib.sha256(z.read(name)).hexdigest() for name in sorted(names)},
        }


def _git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)


def create_snapshot(root, output_dir):
    """Archive HEAD, bypassing working-tree EOL and export transformations."""
    root = Path(root).resolve()
    out = Path(output_dir).resolve()
    if out.is_relative_to(root):
        raise ValueError("Snapshot output must be outside the repository")
    archive = out / "sub_study_starter.zip"
    manifest = out / "snapshot_manifest.json"
    if archive.exists() or manifest.exists():
        raise FileExistsError("Preserve previous snapshot; choose a new output directory")
    commit = _git(root, "rev-parse", "HEAD").decode("ascii").strip()
    entries = []
    for row in _git(root, "ls-tree", "-rlz", "--full-tree", commit).split(b"\0"):
        if not row:
            continue
        meta, path = row.split(b"\t", 1)
        mode, kind, blob, size = meta.decode("ascii").split()
        if kind != "blob" or mode not in {"100644", "100755"}:
            raise ValueError("Only regular tracked files are supported")
        entries.append((path.decode("utf-8"), mode, blob, int(size)))
    _validate_names([entry[0] for entry in entries])
    expected = {}
    out.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        with tempfile.TemporaryDirectory(prefix="starter-", dir=out) as tmp:
            temporary = Path(tmp) / "source.zip"
            batch = subprocess.run(
                ["git", "cat-file", "--batch"], cwd=root, check=True,
                input=("".join(blob + "\n" for _, _, blob, _ in entries)).encode("ascii"),
                capture_output=True,
            ).stdout
            stream = io.BytesIO(batch)
            with ZipFile(temporary, "x", compression=ZIP_DEFLATED) as z:
                for name, mode, blob, size in entries:
                    if stream.readline().decode("ascii").split() != [blob, "blob", str(size)]:
                        raise ValueError("Git blob header mismatch")
                    raw = stream.read(size)
                    if len(raw) != size or stream.read(1) != b"\n":
                        raise ValueError("Git blob size mismatch")
                    expected[name] = hashlib.sha256(raw).hexdigest()
                    info = ZipInfo(name)
                    info.create_system = 3
                    info.external_attr = int(mode, 8) << 16
                    info.compress_type = ZIP_DEFLATED
                    z.writestr(info, raw)
            if stream.read(1):
                raise ValueError("Unexpected trailing Git blob data")
            report = verify(temporary)
            if report["files"] != expected:
                raise ValueError("Archive differs from committed Git blobs")
            report["commit"] = commit
            report["source_bytes"] = "exact_git_blobs"
            with archive.open("xb") as handle:
                created.append(archive)
                handle.write(temporary.read_bytes())
            with manifest.open("x", encoding="utf-8", newline="\n") as handle:
                created.append(manifest)
                json.dump(report, handle, indent=2)
                handle.write("\n")
    except BaseException:
        for path in created:
            path.unlink()
        raise
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    report = create_snapshot(ROOT, args.output_dir)
    print(f"Verified {report['file_count']} exact Git blobs from {report['commit']}; "
          f"archive SHA256 {report['sha256']}")
