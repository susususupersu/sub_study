"""Shared analysis entry point for the management job domain."""
from pathlib import Path
import sys

# Add the repository root so direct execution can import the shared src package.
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data import load_csv  # noqa: E402


def M2_ce_pay_days():  # 연도별 결제 기간 및 결제 수단별 비율 자료
    """Load the original payment days CSV without modifying it."""
    csv_path = ROOT / "data" / "original" / "M2_management" / "csv_xlsx" / "ce_pay_days.csv"
    return load_csv(csv_path)


def M2_consignment_transaction():  # 연도별 하도급 거래 및 결제 방식별 비율 자료
    """Load the original consignment transaction CSV without modifying it."""
    csv_path = ROOT / "data" / "original" / "M2_management" / "csv_xlsx" / "consignment_transcation.csv"
    return load_csv(csv_path)


def M2_consignor_status():  # 위탁기업 규모별 현황 및 거래금액 자료
    """Load the original consignor status CSV without modifying it."""
    csv_path = ROOT / "data" / "original" / "M2_management" / "csv_xlsx" / "consignor_status.csv"
    return load_csv(csv_path)


def M2_cr_coop_act():  # 위탁기업 규모별 동반성장·상생협력 활동 자료
    """Load the original cooperation activity CSV without modifying it."""
    csv_path = ROOT / "data" / "original" / "M2_management" / "csv_xlsx" / "cr_coop_act.csv"
    return load_csv(csv_path)


def M2_main_consignor_unfair_trade_exp():  # 원사업자 불공정거래 경험 및 유형 자료
    """Load the original unfair trade experience CSV without modifying it."""
    csv_path = ROOT / "data" / "original" / "M2_management" / "csv_xlsx" / "main_consignor_unfair_trade_exp.csv"
    return load_csv(csv_path)


def M2_mc_cut_exp_rate():  # 납품단가 인하 요구 경험과 평균 인하율 자료
    """Load the original unit price reduction experience CSV without modifying it."""
    csv_path = ROOT / "data" / "original" / "M2_management" / "csv_xlsx" / "mc_cut_exp_rate.csv"
    return load_csv(csv_path)


def M2_subcontract_status():  # 하도급 거래 기업 수 및 평균 거래금액 자료
    """Load the original subcontract status CSV without modifying it."""
    csv_path = ROOT / "data" / "original" / "M2_management" / "csv_xlsx" / "subcontract_status.csv"
    return load_csv(csv_path)
