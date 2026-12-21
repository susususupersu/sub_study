from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import platform

# 한글 폰트 설정 (Windows: Malgun Gothic, Mac: AppleGothic)
if platform.system() == 'Windows':
    plt.rc('font', family='Malgun Gothic')
elif platform.system() == 'Darwin':
    plt.rc('font', family='AppleGothic')
plt.rcParams['axes.unicode_minus'] = False

# 실제 원본 CSV 위치를 프로젝트 루트 기준으로 찾습니다.
root_path = Path(__file__).resolve().parents[2]
csv_path = (
    root_path
    / "data"
    / "original"
    / "M6_finance"
    / "csv_xlsx"
)

# 1. 데이터 불러오기
file_path = csv_path / "external_loan_experience.csv"
df = pd.read_csv(file_path)

# 2. '전체 -> 소계' 행 추출
total_row = df[df['특성별(1)'] == '전체'].iloc[0]

years = ['2022', '2023', '2024']
data = []

for year in years:
    sample_size = float(total_row[year])
    collateral = float(total_row[f'{year}.1'])
    credit = float(total_row[f'{year}.2'])
    guaranteed = float(total_row[f'{year}.3'])
    no_loan = float(total_row[f'{year}.4'])
    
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

bars = ax1.bar(result_df['연도'], result_df['추산 대출 기업수(개)'], 
               color='#4C72B0', width=0.45, alpha=0.8, label='추산 대출 기업수(개)')
ax1.set_ylabel('추산 대출 기업수 (개)', fontsize=11, color='#4C72B0')
ax1.set_ylim(0, max(result_df['추산 대출 기업수(개)']) * 1.25)

for bar in bars:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2, height + 50, f'{int(height):,}개',
             ha='center', va='bottom', fontsize=10, fontweight='bold')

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