# 라이브러리 불러오기
from pathlib import Path
import pandas as pd

# 이 파일: sub_study/analysis/M4_innovation/repository_answer.py -> parents[2]가 sub_study
ROOT = Path(__file__).resolve().parents[2]
CHAPTER_1_DIR = ROOT / "data" / "original" / "M4_innovation" / "csv_xlsx" / "chapter_1"


def M4_new_business_fields():  # A11A1 추진하고 있는 신사업 분야 (단위: 개, %)
    """A11A1 원본 엑셀을 고치지 않고 읽어요. 제목은 두 줄(연도, 항목), 빈 값은 '-'예요."""
    return pd.read_excel(CHAPTER_1_DIR / "A11A1_raw.xlsx", sheet_name="데이터", header=[0, 1])


def M4_new_business_stages():  # A12 신사업 추진 단계 (단위: 개, %)
    """A12 원본 엑셀을 고치지 않고 읽어요. 제목은 두 줄(연도, 항목), 빈 값은 '-'예요."""
    return pd.read_excel(CHAPTER_1_DIR / "A12_raw.xlsx", sheet_name="데이터", header=[0, 1])


def M4_new_business_sales_share():  # A111 신사업 매출 비중 (단위: 개, %)
    """A111 원본 엑셀을 고치지 않고 읽어요. 제목은 두 줄(연도, 항목), 빈 값은 '-'예요."""
    return pd.read_excel(CHAPTER_1_DIR / "A111_raw.xlsx", sheet_name="데이터", header=[0, 1])


# 이 파일을 직접 실행했을 때만 돌아가요. 다른 파일에서 import할 때는 실행되지 않아요.
if __name__ == "__main__":
    print("A11A1 분야:", M4_new_business_fields().shape)
    print("A12 단계:", M4_new_business_stages().shape)
    print("A111 매출 비중:", M4_new_business_sales_share().shape)
