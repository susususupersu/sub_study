"""Shared analysis entry point for the management job domain."""
from pathlib import Path
import sys

# Add the repository root so direct execution can import the shared src package.
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data import load_csv  # noqa: E402


def M2_mid_firm_consignment():
    """Load the original consignment-transaction CSV without modifying it."""
    csv_path = (
        ROOT
        / "data"
        / "processed"
        / "M2_management"
        / "merged_mid_firm_consignment.csv"
    )
    return load_csv(csv_path)


if __name__ == "__main__":
    # Load the merged consignment CSV through the M2 repository function.
    consignment_transaction_df = M2_mid_firm_consignment()
    print(f"Rows: {len(consignment_transaction_df):,}")
    print(f"Columns: {len(consignment_transaction_df.columns):,}")
    print(consignment_transaction_df.head().to_string(index=False))
