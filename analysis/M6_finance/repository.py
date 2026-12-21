"""Shared analysis entry point for the management job domain."""
from pathlib import Path
import sys

# Add the repository root so direct execution can import the shared src package.
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data import load_csv  # noqa: E402


def M6_interest_rate_collateral():
    """Load the original interest-rate-collateral CSV without modifying it."""
    csv_path = (
        ROOT
        / "data"
        / "original"
        / "M6_finance"
        / "csv_xlsx"
        / "interest_rate_collateral.csv"
    )
    return load_csv(csv_path)

from pathlib import Path

csv_path = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "original"
    / "M6_finance"
    / "csv_xlsx"
    / "external_loan_experience.csv"
)
df = pd.read_csv(csv_path)


if __name__ == "__main__":
    interest_rate_collateral_df = M6_interest_rate_collateral()
    print(f"Rows: {len(interest_rate_collateral_df):,}")
    print(f"Columns: {len(interest_rate_collateral_df.columns):,}")
    print(interest_rate_collateral_df.head().to_string(index=False))
