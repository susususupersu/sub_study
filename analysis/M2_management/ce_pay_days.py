# 실행 방법: uv run python -m  M2_management.ce_pay_days
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
import seaborn as sns
from scipy import stats
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import mean_squared_error, r2_score

from M2_management.repository import M2_ce_pay_days

# M2 전처리 데이터 경로의 수·위탁 거래 CSV를 읽고 분석용 복사본을 만듭니다.
df = M2_ce_pay_days().copy()

# ── 1. 불러온 데이터 정리 ───────────────────────────
columns = ["group", "category"]
for year in range(2020, 2025):
    columns += [f"{year}_사례수", f"{year}_결제기간", f"{year}_현금", f"{year}_어음대체", f"{year}_어음"]

df.columns = columns
df = df.iloc[2:].reset_index(drop=True)  # 제목 2행 제외

# 숫자 컬럼 변환: "-"는 0이 아니라 결측값(NaN)
for col in columns[2:]:
    df[col] = pd.to_numeric(df[col].replace("-", np.nan))

# ── 2. 데이터 구조 확인 ─────────────────────────────
print("행, 열:", df.shape)
print(df.head())
print(df.dtypes)  # 숫자 컬럼이 float/int인지 확인

# ── 3. 결측값 확인 ──────────────────────────────────
print("\n[컬럼별 결측값 개수]")
print(df.isna().sum())

print("\n[결측값이 있는 행]")
missing = df[df.isna().any(axis=1)]
print(missing[["group", "category"]])
# 결측값은 0으로 채우거나 지우지 않습니다(해당 연도에 없는 분류일 수 있음).

# ── 4. 중복 확인 ────────────────────────────────────
print("\n완전히 같은 행:", df.duplicated().sum())
print("분류(group + category)가 겹치는 행:", df.duplicated(["group", "category"]).sum())

# ── 5. 기초통계 ─────────────────────────────────────
# 전체, 업종별 등이 한 표에 섞여 있으므로 한 분류만 골라서 봅니다.
print("\n[분류 기준 목록]")
print(df["group"].unique())

# 전체값
total = df[df["group"] == "전체"]
print("\n[전체: 연도별 평균 결제기간]")
print(total.filter(like="결제기간").T)

# 세부업종별 2024년 (다른 연도나 분류는 여기만 바꾸면 됩니다)
sector = df[df["group"] == "세부업종별"]
cols = ["2024_사례수", "2024_결제기간", "2024_현금", "2024_어음대체", "2024_어음"]
print("\n[세부업종별 2024년]")
print(sector[["category"] + cols])

print("\n[세부업종별 2024년 기초통계]")
print(sector[cols[1:]].describe().round(1))  # 업종 간 단순 통계(전체 평균과 다름)
# 사례수가 30 미만인 업종은 해석에 주의하세요.
