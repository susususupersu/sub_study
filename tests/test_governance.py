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
