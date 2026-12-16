"""Six job areas and current local CSV counts."""
from src.config import ROOT
from src.team import load_team_config

TEAM = load_team_config()
DOMAIN_PAGES = tuple(
    {
        "key": member["proposed_area"],
        "label": member["job_function"],
        "job_function": member["job_function"],
        "domain_label": member["domain_label"],
        "page": member["dashboard_page"],
        "icon": member["icon"],
        "focus": member["scope"],
    }
    for member in TEAM["members"]
)


def workspace_summary():
    original = ROOT / "data" / "original"
    processed = ROOT / "data" / "processed"
    return {
        "members": len(TEAM["members"]),
        "raw_csvs": len(list(original.rglob("*.csv"))) if original.exists() else 0,
        "processed_csvs": len(list(processed.rglob("*.csv"))) if processed.exists() else 0,
    }
