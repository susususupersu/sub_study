"""Small reusable preview helper for the six job-specific analysis starters."""
from src.config import ROOT
from src.console import ensure_console_encoding
from src.data import load_csv
from src.team import load_team_config


def preview_domain(domain):
    ensure_console_encoding()
    team = load_team_config()
    matches = [
        (index, member)
        for index, member in enumerate(team["members"], start=1)
        if member["proposed_area"] == domain
    ]
    if len(matches) != 1:
        raise ValueError(f"Unknown analysis domain: {domain}")

    index, member = matches[0]
    folder = f"{index:02}_{domain}"
    data_dir = ROOT / "data" / "processed" / folder
    files = sorted(data_dir.glob("*.csv")) if data_dir.exists() else []

    print(f"{member['job_function']} / {member['domain_label']}")
    if not files:
        print(f"No processed CSV yet. Save cleaned data in: {data_dir.relative_to(ROOT)}")
        return

    for path in files:
        frame = load_csv(path)
        print()
        print(f"{path.name}: {len(frame):,} rows × {len(frame.columns):,} columns")
        print("Columns:", ", ".join(map(str, frame.columns)))
        numeric = frame.select_dtypes(include="number")
        if not numeric.empty:
            print(numeric.describe().round(2).to_string())
