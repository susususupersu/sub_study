from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import platform

# 한글 폰트 설정
if platform.system() == 'Windows':
    plt.rc('font', family='Malgun Gothic')
elif platform.system() == 'Darwin':
    plt.rc('font', family='AppleGothic')
plt.rcParams['axes.unicode_minus'] = False

# 경로 설정
root_path = Path(__file__).resolve().parents[2]
csv_path = root_path / "data" / "original" / "M6_finance" / "csv_xlsx"

# 1. 정책자금 활용 경험 추이 (파일명 .csv.csv 주의!)
exp_df = pd.read_csv(csv_path / "policy_fund_experience.csv.csv")
exp_total = exp_df[exp_df['특성별(1)'] == '전체'].iloc[0]

years = ['2020', '2021', '2022', '2023', '2024']
exp_data = []
for year in years:
    exp_data.append({
        '연도': year,
        '사례수(개)': int(float(exp_total[year])),
        '활용(예, %)': float(exp_total[f'{year}.1']),
        '미활용(아니오, %)': float(exp_total[f'{year}.2'])
    })
exp_res = pd.DataFrame(exp_data)
print("=== [질문 4-1] 정책자금 활용 경험 추이 (2020~2024) ===")
print(exp_res.to_string(index=False))

# 2. 정책자금 미활용 이유 분석
reason_df = pd.read_csv(csv_path / "policy_fund_nonuse_reason.csv")
reason_header = reason_df.iloc[0]
reason_total = reason_df[reason_df['특성별(1)'] == '전체'].iloc[0]

print("\n=== [질문 4-2] 정책자금 미활용 이유 연도별 상위 항목 ===")
for year in years:
    year_cols = [c for c in reason_df.columns if c == year or c.startswith(f"{year}.")]
    items = []
    for col in year_cols:
        name = str(reason_header[col]).strip()
        if '사례수' not in name:
            items.append((name.replace(' (%)', ''), float(reason_total[col])))
    items.sort(key=lambda x: x[1], reverse=True)
    top3 = ", ".join([f"{k}({v}%)" for k, v in items[:3]])
    print(f"{year}년: {top3}")

# 3. 시각화 (활용 비율 추이 + 2024년 미활용 이유)
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# 왼쪽: 연도별 정책자금 활용 경험 비율 (%)
bars = axes[0].bar(exp_res['연도'], exp_res['활용(예, %)'], color='#55A868', width=0.5)
for bar in bars:
    h = bar.get_height()
    axes[0].text(bar.get_x() + bar.get_width()/2, h + 0.3, f"{h}%",
                 ha='center', va='bottom', fontweight='bold')
axes[0].set_title('정책자금 활용 경험 비율 추이 (2020~2024)', fontsize=12)
axes[0].set_ylabel('비중 (%)')
axes[0].set_ylim(0, 14)
axes[0].grid(axis='y', linestyle='--', alpha=0.4)

# 오른쪽: 2024년 정책자금 미활용 이유
cols_2024 = [c for c in reason_df.columns if c.startswith("2024.")]
labels_2024 = [str(reason_header[c]).replace(' (%)', '') for c in cols_2024]
vals_2024 = [float(reason_total[c]) for c in cols_2024]

sorted_pairs = sorted(zip(labels_2024, vals_2024), key=lambda x: x[1])
s_labels, s_vals = zip(*sorted_pairs)

axes[1].barh(s_labels, s_vals, color='#C44E52', alpha=0.85)
for i, v in enumerate(s_vals):
    axes[1].text(v + 0.5, i, f"{v}%", va='center', fontsize=9)
axes[1].set_title('2024년 정책자금 미활용 이유 (%)', fontsize=12)
axes[1].set_xlabel('비중 (%)')
axes[1].set_xlim(0, max(s_vals) + 6)
axes[1].grid(axis='x', linestyle='--', alpha=0.4)

plt.tight_layout()
plt.show()