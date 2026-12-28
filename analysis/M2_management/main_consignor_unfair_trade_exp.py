# 실행 방법: uv run python -m M2_management.main_consignor_unfair_trade_exp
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

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from M2_management.repository import M2_main_consignor_unfair_trade_exp

# 원본 주거래 위탁기업 불공정거래 경험 데이터를 복사본으로 불러옵니다.
df = M2_main_consignor_unfair_trade_exp().copy()
