"""Canonical six-member role and analysis-domain registry."""
import json
from pathlib import Path

from src.config import ROOT

EXPECTED_DOMAIN_ORDER = ("structure", "management", "employment", "innovation", "market", "finance")
REQUIRED_MEMBER_FIELDS = (
    "id", "branch_prefix", "workspace", "proposed_area", "domain_label", "job_function",
    "scope", "dashboard_page", "icon", "assignee",
)


def load_team_config(path=None):
    source = Path(path) if path is not None else ROOT / "config/team.json"
    config = json.loads(source.read_text(encoding="utf-8"))
    members = config.get("members")
    if not isinstance(members, list) or len(members) != 6:
        raise ValueError("Team configuration must contain exactly six members")
    if [member.get("id") for member in members] != [f"member_{i:02}" for i in range(1, 7)]:
        raise ValueError("Team members must be ordered member_01 through member_06")
    if tuple(member.get("proposed_area") for member in members) != EXPECTED_DOMAIN_ORDER:
        raise ValueError("Six analysis-domain codes or their order changed")
    for member in members:
        expected_prefix = f"tasks/member-{int(member['id'][-2:]):02}"
        if member.get("branch_prefix") != expected_prefix:
            raise ValueError(f"{member['id']} branch_prefix must be {expected_prefix}")
        missing = [field for field in REQUIRED_MEMBER_FIELDS if field not in member]
        if missing:
            raise ValueError(f"{member.get('id', 'unknown')} missing fields: {', '.join(missing)}")
        for field in ("domain_label", "job_function", "scope", "dashboard_page", "icon"):
            if not isinstance(member[field], str) or not member[field].strip():
                raise ValueError(f"{member['id']} has a blank {field}")
    for field in ("branch_prefix", "workspace", "proposed_area", "job_function", "dashboard_page"):
        values = [member[field] for member in members]
        if len(set(values)) != len(values):
            raise ValueError(f"Team configuration contains duplicate {field}")
    # Pending is the initial state, not a permanent restriction on team operation.
    import re
    status = config.get("assignment_status")
    accounts = [member["assignee"] for member in members]
    if status == "awaiting_member_accounts":
        if any(account is not None for account in accounts):
            raise ValueError("Pending assignment must not contain unconfirmed accounts")
    elif status == "confirmed":
        if any(not isinstance(account, str) or not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?", account) or "--" in account for account in accounts):
            raise ValueError("Confirmed assignment requires six valid GitHub usernames")
        if len({account.casefold() for account in accounts}) != 6:
            raise ValueError("Confirmed assignment contains duplicate accounts")
    else:
        raise ValueError("Unknown team assignment status")
    return config


def member_for_domain(domain_code, config=None):
    config = config or load_team_config()
    matches = [member for member in config["members"] if member["proposed_area"] == domain_code]
    if len(matches) != 1:
        raise ValueError(f"Unknown or ambiguous analysis-domain code: {domain_code}")
    return matches[0]
