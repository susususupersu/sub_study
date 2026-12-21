# 실행 방법: uv run python -m  M6_management.analysis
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
from M6_finance.repository import M6_interest_rate_collateral

# repository.py의 함수를 실행해 CSV 파일을 불러옵니다.
df = M6_interest_rate_collateral().copy()

print(df.head())

import pandas as pd
import matplotlib.pyplot as plt
import platform

# 한글 폰트 설정 (Windows: Malgun Gothic, Mac: AppleGothic)
if platform.system() == 'Windows':
    plt.rc('font', family='Malgun Gothic')
elif platform.system() == 'Darwin':
    plt.rc('font', family='AppleGothic')
plt.rcParams['axes.unicode_minus'] = False

# 1. 데이터 불러오기
df = pd.read_csv('external_loan_experience.csv')

# 2. '전체 -> 소계' 행 추출 (인덱스 1번 행이 전체 소계)
total_row = df[df['특성별(1)'] == '전체'].iloc[0]

years = ['2022', '2023', '2024']
data = []

for year in years:
    # 컬럼 구조: year(사례수), .1(담보), .2(신용), .3(보증), .4(경험 없음)
    sample_size = float(total_row[year])
    collateral = float(total_row[f'{year}.1'])
    credit = float(total_row[f'{year}.2'])
    guaranteed = float(total_row[f'{year}.3'])
    no_loan = float(total_row[f'{year}.4'])
    
    # 대출 경험이 있는 기업 비율 및 추산 기업 수
    has_loan_pct = round(100 - no_loan, 1)
    has_loan_count = round(sample_size * (has_loan_pct / 100))
    
    data.append({
        '연도': year,
        '전체 기업수(개)': sample_size,
        '대출 경험 비율(%)': has_loan_pct,
        '대출 경험 없음(%)': no_loan,
        '추산 대출 기업수(개)': has_loan_count,
        '담보대출(%)': collateral,
        '신용대출(%)': credit,
        '보증대출(%)': guaranteed
    })

result_df = pd.DataFrame(data)
print("=== [질문 1] 중견기업 외부 대출 경험 추이 (2022~2024) ===")
print(result_df.to_string(index=False))

# 3. 시각화
fig, ax1 = plt.subplots(figsize=(9, 5))

# 막대 그래프: 대출 경험이 있는 기업 수(추산)
bars = ax1.bar(result_df['연도'], result_df['추산 대출 기업수(개)'], 
               color='#4C72B0', width=0.45, alpha=0.8, label='추산 대출 기업수(개)')
ax1.set_ylabel('추산 대출 기업수 (개)', fontsize=11, color='#4C72B0')
ax1.set_ylim(0, max(result_df['추산 대출 기업수(개)']) * 1.25)

for bar in bars:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2, height + 50, f'{int(height):,}개',
             ha='center', va='bottom', fontsize=10, fontweight='bold')

# 꺾은선 그래프: 대출 경험 비율(%)
ax2 = ax1.twinx()
line = ax2.plot(result_df['연도'], result_df['대출 경험 비율(%)'], 
                color='#C44E52', marker='o', linewidth=2.5, markersize=8, label='대출 경험 비율(%)')
ax2.set_ylabel('대출 경험 비율 (%)', fontsize=11, color='#C44E52')
ax2.set_ylim(0, 70)

for i, pct in enumerate(result_df['대출 경험 비율(%)']):
    ax2.text(i, pct + 2.5, f'{pct}%', ha='center', va='bottom', 
             fontsize=10, fontweight='bold', color='#C44E52')

plt.title('중견기업 외부 대출 경험 비율 및 추산 기업수 변화 (2022~2024)', fontsize=13, pad=15)
plt.grid(axis='y', linestyle='--', alpha=0.4)
plt.tight_layout()
plt.show()