"""Local-only six-member collaboration simulation on one Windows PC."""
from __future__ import annotations
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
import sys
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.team import load_team_config  # noqa: E402


def simulation_branch_name(member: dict, index: int) -> str:
    return f"{member['branch_prefix']}/999{index:02d}-single-pc-validation"


def simulated_identity(member: dict) -> tuple[str, str]:
    return f"Simulation {member['id']}", f"{member['id']}@single-pc.invalid"


def powershell_batch_command(script: str | Path, interpreter: str | Path) -> str:
    """Invoke a batch file through PowerShell without cmd.exe quote escaping bugs."""
    def quote(value: str | Path) -> str:
        return "'" + str(value).replace("'", "''") + "'"

    return f"& {quote(script)} {quote(interpreter)}; exit $LASTEXITCODE"


def reviewer_assignments(members: list[dict]) -> list[dict]:
    if len(members) != 6:
        raise ValueError("Exactly six members are required")
    return [
        {"author": m["id"], "reviewer": members[(i + 1) % 6]["id"],
         "human_review": False}
        for i, m in enumerate(members)
    ]


def synthetic_member_payload(member: dict) -> dict:
    return {
        "simulation_only": True,
        "member_id": member["id"],
        "job_function": member["job_function"],
        "domain": member["proposed_area"],
        "github_account": None,
        "real_kosis_observations": 0,
    }


def validate_output_path(output_dir: str | Path, repo_root: Path = ROOT) -> Path:
    path = Path(output_dir).expanduser().resolve()
    root = Path(repo_root).resolve()
    if path == root or root in path.parents:
        raise ValueError("Output directory must be outside the source repository")
    if path.exists():
        raise FileExistsError(f"Refusing to overwrite existing path: {path}")
    return path


def run(command, cwd=None, check=True, timeout=2400):
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    result = subprocess.run(
        [str(x) for x in command], cwd=str(cwd) if cwd else None,
        env=env, capture_output=True, text=True, encoding="utf-8",
        errors="replace", timeout=timeout,
    )
    if check and result.returncode:
        raise RuntimeError((result.stdout + "\n" + result.stderr)[-5000:])
    return result


def log_run(command, cwd, log_path, timeout=2400):
    result = run(command, cwd=cwd, check=False, timeout=timeout)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.write_text(result.stdout + "\n--- STDERR ---\n" + result.stderr,
                        encoding="utf-8")
    return result


def source_state():
    branch = run(["git", "branch", "--show-current"], ROOT).stdout.strip()
    if branch != "setup/six-role-integration":
        raise RuntimeError(f"Unexpected source branch: {branch}")
    if run(["git", "status", "--porcelain", "--untracked-files=all"], ROOT).stdout.strip():
        raise RuntimeError("Source worktree must be clean")
    head = run(["git", "rev-parse", "HEAD"], ROOT).stdout.strip()
    remote = run(["git", "remote", "get-url", "origin"], ROOT).stdout.strip()
    remote_head = run(["git", "ls-remote", remote, f"refs/heads/{branch}"]).stdout.split()
    if not remote_head or remote_head[0] != head:
        raise RuntimeError("Source HEAD is not the latest remote branch")
    return branch, head, remote


def py_version(exe):
    return run([str(exe), "-c",
                "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}')"]).stdout.strip()


def create_origin(out, branch, remote):
    origin = out / "local-origin.git"
    run(["git", "init", "--bare", str(origin)], out)
    run(["git", "--git-dir", str(origin), "fetch", str(ROOT),
         f"refs/heads/{branch}:refs/heads/{branch}"])
    run(["git", "--git-dir", str(origin), "fetch", remote,
         "refs/heads/main:refs/heads/main"])
    run(["git", "--git-dir", str(origin), "symbolic-ref", "HEAD",
         f"refs/heads/{branch}"])
    run(["git", "--git-dir", str(origin), "config", "receive.denyNonFastForwards", "true"])
    run(["git", "--git-dir", str(origin), "config", "receive.denyDeletes", "true"])
    hook = origin / "hooks" / "pre-receive"
    hook.write_text(
        "#!/bin/sh\nwhile read old new ref; do\n"
        "if [ \"$ref\" = \"refs/heads/main\" ]; then\n"
        "echo 'single-PC simulation protects main' >&2\nexit 1\nfi\ndone\nexit 0\n",
        encoding="utf-8", newline="\n",
    )
    os.chmod(hook, 0o755)
    return origin, run(["git", "--git-dir", str(origin), "rev-parse",
                        "refs/heads/main"]).stdout.strip()


def create_member(out, origin, member, index):
    workspace = out / "members" / member["id"]
    workspace.parent.mkdir(parents=True, exist_ok=True)
    run(["git", "clone", str(origin), str(workspace)], out)
    name, email = simulated_identity(member)
    run(["git", "config", "--local", "user.name", name], workspace)
    run(["git", "config", "--local", "user.email", email], workspace)
    run(["git", "switch", "-c", simulation_branch_name(member, index)], workspace)

    folder = workspace / "single_pc_validation" / member["id"]
    folder.mkdir(parents=True)
    (folder / "simulation.json").write_text(
        json.dumps(synthetic_member_payload(member), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (folder / "README.md").write_text(
        "# Local simulation only\n\n"
        "Not actual team work, KOSIS data, analysis, or portfolio evidence.\n"
        f"- Member: {member['id']}\n- Role: {member['job_function']}\n"
        f"- Domain: {member['proposed_area']}\n",
        encoding="utf-8",
    )
    (folder / "module.py").write_text(
        f'MEMBER_ID = "{member["id"]}"\n'
        f'JOB_FUNCTION = "{member["job_function"]}"\n'
        f'DOMAIN = "{member["proposed_area"]}"\n'
        "SIMULATION_ONLY = True\n"
        "def contribution_identity():\n"
        "    return MEMBER_ID, JOB_FUNCTION, DOMAIN\n",
        encoding="utf-8",
    )
    if index in (1, 2):
        (workspace / "single_pc_validation" / "shared-conflict.txt").write_text(
            f"{member['id']} proposal\n", encoding="utf-8"
        )

    run(["git", "add", "single_pc_validation"], workspace)
    run(["git", "-c", "commit.gpgsign=false", "commit", "-m",
         f"test: simulate {member['id']} isolated contribution"], workspace)
    commit = run(["git", "rev-parse", "HEAD"], workspace).stdout.strip()
    return {
        "member_id": member["id"],
        "job_function": member["job_function"],
        "domain": member["proposed_area"],
        "branch": simulation_branch_name(member, index),
        "workspace": str(workspace),
        "simulated_git_name": name,
        "simulated_git_email": email,
        "commit": commit,
        "python_expected": "3.12" if index in (1, 3, 5) else "3.13",
        "push": "pending",
        "setup": "pending",
        "full_ci": "pending",
    }


def push_member(info):
    workspace = Path(info["workspace"])
    result = run(["git", "push", "-u", "origin", info["branch"]],
                 workspace, check=False)
    if result.returncode:
        raise RuntimeError(f"Local push failed for {info['member_id']}: {result.stderr}")
    remote = run(["git", "ls-remote", "--heads", "origin", info["branch"]],
                 workspace).stdout.split()
    if not remote or remote[0] != info["commit"]:
        raise RuntimeError(f"Local origin did not retain {info['member_id']} branch")
    info["push"] = "passed"


def review_branch(author, reviewer, base_sha):
    workspace = Path(reviewer["workspace"])
    ref = f"refs/remotes/origin/{author['branch']}"
    run(["git", "fetch", "origin", f"{author['branch']}:{ref}"], workspace)
    run(["git", "diff", "--check", f"{base_sha}..{ref}"], workspace)
    changed = run(["git", "diff", "--name-only", f"{base_sha}..{ref}"],
                  workspace).stdout.splitlines()
    if not changed or any(not p.startswith("single_pc_validation/") for p in changed):
        raise RuntimeError(f"Unexpected files in simulated review: {changed}")
    return {
        "author": author["member_id"],
        "reviewer": reviewer["member_id"],
        "diff_check": "passed",
        "human_review": False,
        "changed_files": changed,
    }


def merge_all(out, origin, members, infos, base_sha):
    integration = out / "integration"
    run(["git", "clone", str(origin), str(integration)], out)
    run(["git", "config", "--local", "user.name", "Single-PC Integration Simulator"], integration)
    run(["git", "config", "--local", "user.email", "integration@single-pc.invalid"], integration)
    branch = "validation/single-pc-integration"
    run(["git", "switch", "-c", branch], integration)
    conflict_resolved = False

    for index, info in enumerate(infos, start=1):
        ref = f"refs/remotes/origin/{info['branch']}"
        run(["git", "fetch", "origin", f"{info['branch']}:{ref}"], integration)
        result = run(["git", "merge", "--no-ff", "--no-edit", ref],
                     integration, check=False)
        if index == 2:
            conflict_file = integration / "single_pc_validation" / "shared-conflict.txt"
            if result.returncode == 0 or not conflict_file.is_file():
                raise RuntimeError("Expected member_01/member_02 conflict did not occur")
            text = conflict_file.read_text(encoding="utf-8")
            if "<<<<<<<" not in text or "=======" not in text:
                raise RuntimeError("Git conflict markers were not generated")
            conflict_file.write_text(
                "member_01 proposal retained\nmember_02 proposal incorporated\n",
                encoding="utf-8",
            )
            run(["git", "add", "single_pc_validation/shared-conflict.txt"], integration)
            run(["git", "-c", "commit.gpgsign=false", "commit", "-m",
                 "test: resolve simulated member merge conflict"], integration)
            conflict_resolved = True
        elif result.returncode:
            raise RuntimeError(f"Unexpected merge error for {info['member_id']}: {result.stderr}")

    for member in members:
        folder = integration / "single_pc_validation" / member["id"]
        for filename in ("README.md", "simulation.json", "module.py"):
            if not (folder / filename).is_file():
                raise RuntimeError(f"Missing merged artifact: {member['id']}/{filename}")
    if not conflict_resolved:
        raise RuntimeError("Merge conflict test was not completed")

    run(["git", "push", "-u", "origin", branch], integration)
    integration_sha = run(["git", "rev-parse", "HEAD"], integration).stdout.strip()
    force = run(["git", "push", "--force", "origin",
                 f"{base_sha}:refs/heads/{branch}"], integration, check=False)
    if force.returncode == 0:
        raise RuntimeError("Local origin accepted a non-fast-forward force push")
    remote = run(["git", "ls-remote", "--heads", "origin", branch],
                 integration).stdout.split()
    if not remote or remote[0] != integration_sha:
        raise RuntimeError("Integration ref changed after rejected force push")
    return {
        "workspace": str(integration),
        "branch": branch,
        "commit": integration_sha,
        "six_member_merge": "passed",
        "merge_conflict_resolution": "passed",
        "force_push_rejection": "passed",
    }


def write_report(out, report):
    (out / "report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    rows = [
        "# Single-PC six-member validation",
        "",
        f"- Source commit: {report.get('source_commit', 'unknown')}",
        f"- Main baseline: {report.get('main_sha', 'unknown')}",
        "- GitHub writes: **0**",
        "- Real KOSIS observations: **0**",
        "- Human peer reviews: **not performed**",
        "- Actual six Windows accounts/PCs: **not simulated**",
        "",
        "| Member | Role | Python | Git push | Setup | Full CI |",
        "|---|---|---:|---|---|---|",
    ]
    for item in report.get("members", []):
        rows.append(
            f"| {item['member_id']} | {item['job_function']} | "
            f"{item.get('python_actual', item['python_expected'])} | "
            f"{item.get('push', 'pending')} | {item.get('setup', 'pending')} | "
            f"{item.get('full_ci', 'pending')} |"
        )
    rows += [
        "",
        "## Collaboration simulation",
        "",
        f"- Isolated clones: {report.get('clone_count', 0)}",
        f"- Concurrent local pushes: {report.get('concurrent_push', 'not run')}",
        f"- Automated peer diff checks: {report.get('local_reviews', 'not run')}",
        f"- Main direct push protection: {report.get('main_protection', 'not run')}",
        f"- Merge simulation: {report.get('merge', {}).get('six_member_merge', 'not run')}",
        "",
        "## Limitations",
        "",
        "- One physical Windows PC and one Windows user account.",
        "- Synthetic Git identities use the reserved .invalid domain.",
        "- Pushes target only a temporary local bare repository, never GitHub.",
        "- Automated diff checks do not replace human review or real GitHub permissions.",
        "- Separate virtual environments do not reproduce hardware, network, or OS-user isolation.",
        "- Synthetic branch files are not real contributions, data, analysis, or portfolio evidence.",
        "",
        "## Errors",
        "",
    ]
    rows.extend([f"- {x}" for x in report.get("errors", [])] or ["- None"])
    (out / "report.md").write_text("\n".join(rows) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Simulate six isolated sub_study members on one Windows PC."
    )
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--python312")
    parser.add_argument("--python313")
    parser.add_argument("--execute", action="store_true",
                        help="Create local clones/environments and run validation.")
    args = parser.parse_args()

    if not args.execute:
        print("Plan only. Add --execute to create six local clones and environments.")
        print("No files, branches, or Git refs have been created.")
        return 0
    if os.name != "nt":
        raise SystemExit("This validation runner currently targets Windows only.")
    if not args.python312 or not args.python313:
        raise SystemExit("--python312 and --python313 executable paths are required.")

    out = validate_output_path(args.output_dir)
    py312 = Path(args.python312).expanduser().resolve()
    py313 = Path(args.python313).expanduser().resolve()
    if not py312.is_file() or py_version(py312).split(".")[:2] != ["3", "12"]:
        raise SystemExit(f"Invalid Python 3.12 executable: {py312}")
    if not py313.is_file() or py_version(py313).split(".")[:2] != ["3", "13"]:
        raise SystemExit(f"Invalid Python 3.13 executable: {py313}")

    branch, head, remote = source_state()
    members = load_team_config()["members"]
    if len(members) != 6:
        raise SystemExit("config/team.json must contain six members")

    out.mkdir(parents=True, exist_ok=False)
    (out / "logs").mkdir()
    report = {
        "started_at": datetime.now(timezone.utc).isoformat(),
        "source_branch": branch,
        "source_commit": head,
        "remote_url_read_only": remote,
        "platform": sys.platform,
        "python312": str(py312),
        "python313": str(py313),
        "clone_count": 0,
        "members": [],
        "errors": [],
        "github_writes": 0,
        "real_kosis_observations": 0,
        "human_peer_reviews": 0,
    }
    infos = []
    try:
        origin, main_sha = create_origin(out, branch, remote)
        report["main_sha"] = main_sha
        report["local_origin"] = str(origin)

        for index, member in enumerate(members, start=1):
            infos.append(create_member(out, origin, member, index))
        report["clone_count"] = len(infos)

        with ThreadPoolExecutor(max_workers=6) as pool:
            list(pool.map(push_member, infos))
        report["concurrent_push"] = "6/6 passed"

        attempt = run(
            ["git", "push", "origin", "HEAD:refs/heads/main"],
            Path(infos[0]["workspace"]), check=False,
        )
        output = attempt.stdout + attempt.stderr
        main_after = run(
            ["git", "--git-dir", str(origin), "rev-parse", "refs/heads/main"]
        ).stdout.strip()
        if attempt.returncode == 0 or "single-PC simulation protects main" not in output:
            raise RuntimeError("Local hook did not reject a direct main push")
        if main_after != main_sha:
            raise RuntimeError("Local main ref changed after rejected direct push")
        report["main_protection"] = "direct push rejected; main SHA unchanged"

        reviews = []
        assignments = reviewer_assignments(members)
        for assignment in assignments:
            author = next(x for x in infos if x["member_id"] == assignment["author"])
            reviewer = next(x for x in infos if x["member_id"] == assignment["reviewer"])
            reviews.append(review_branch(author, reviewer, head))
        report["review_matrix"] = reviews
        report["local_reviews"] = "6/6 automated diff checks passed"

        for info in infos:
            workspace = Path(info["workspace"])
            expected = info["python_expected"]
            interpreter = py312 if expected == "3.12" else py313
            setup_log = out / "logs" / f"{info['member_id']}_setup.log"
            setup_script = workspace / "scripts" / "setup.bat"
            command = powershell_batch_command(setup_script, interpreter)
            setup = log_run(
                [
                    "powershell.exe",
                    "-NoLogo",
                    "-NoProfile",
                    "-NonInteractive",
                    "-Command",
                    command,
                ],
                workspace,
                setup_log,
                timeout=1800,
            )
            info["setup"] = "passed" if setup.returncode == 0 else "failed"
            info["setup_log"] = str(setup_log)
            if setup.returncode:
                report["errors"].append(f"{info['member_id']} setup failed; see {setup_log}")
                info["full_ci"] = "not run"
                continue

            venv_python = workspace / ".venv" / "Scripts" / "python.exe"
            actual = py_version(venv_python)
            info["python_actual"] = actual
            if actual.split(".")[:2] != expected.split("."):
                info["setup"] = "failed: wrong Python version"
                report["errors"].append(
                    f"{info['member_id']} expected {expected}, received {actual}"
                )
                info["full_ci"] = "not run"
                continue

            ci_log = out / "logs" / f"{info['member_id']}_ci_validate.log"
            ci = log_run(
                [str(venv_python), "scripts/ci_validate.py"],
                workspace,
                ci_log,
                timeout=2400,
            )
            info["full_ci"] = "passed" if ci.returncode == 0 else "failed"
            info["ci_log"] = str(ci_log)
            if ci.returncode:
                report["errors"].append(f"{info['member_id']} full CI failed; see {ci_log}")

            status = run(
                ["git", "status", "--porcelain", "--untracked-files=all"], workspace
            ).stdout.strip()
            info["git_worktree"] = "clean" if not status else "dirty"
            if status:
                report["errors"].append(
                    f"{info['member_id']} worktree dirty after validation: {status}"
                )

        report["members"] = infos
        if all(info["full_ci"] == "passed" for info in infos):
            report["merge"] = merge_all(out, origin, members, infos, head)
        else:
            report["merge"] = {"six_member_merge": "skipped because one or more CI runs failed"}
        report["completed_at"] = datetime.now(timezone.utc).isoformat()
    except Exception as exc:
        report["fatal_error"] = f"{type(exc).__name__}: {exc}"
        report["errors"].append(report["fatal_error"])
    finally:
        report["members"] = infos
        write_report(out, report)

    print(f"Report: {out / 'report.md'}")
    print(f"JSON:   {out / 'report.json'}")
    print(f"GitHub writes: {report.get('github_writes', 0)}")
    print(f"Errors: {len(report.get('errors', []))}")
    return 1 if report.get("errors") else 0


if __name__ == "__main__":
    raise SystemExit(main())
