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
file_path = csv_path / "funding_source_ratio.csv"
df = pd.read_csv(file_path)

# 0번 행은 세부 항목명, '전체 -> 소계' 행 추출
sub_headers = df.iloc[0]
total_row = df[df['특성별(1)'] == '전체'].iloc[0]

years = ['2020', '2021', '2022', '2023', '2024']
summary_data = []
detail_data = []

for year in years:
    # 해당 연도에 속하는 모든 컬럼 찾기 (예: '2020', '2020.1', ...)
    year_cols = [c for c in df.columns if c == year or c.startswith(f"{year}.")]
    
    internal = 0.0
    external = 0.0
    etc = 0.0
    row_detail = {'연도': year}
    
    for col in year_cols:
        item_name = str(sub_headers[col]).strip()
        val = float(total_row[col])
        
        if '사례수' in item_name:
            row_detail['사례수(개)'] = int(val)
        elif '내부 유보자금' in item_name:
            internal += val
            row_detail[item_name] = val
        elif '기타' in item_name:
            etc += val
            row_detail[item_name] = val
        else:
            # 시중은행 차입, 회사채 발행, 펀드 등 투자유치, IPO, 정부정책 자금활용, 보증기관 활용
            external += val
            row_detail[item_name] = val
            
    summary_data.append({
        '연도': year,
        '내부 유보금(%)': round(internal, 1),
        '외부자본 합계(%)': round(external, 1),
        '기타(%)': round(etc, 1)
    })
    detail_data.append(row_detail)

summary_df = pd.DataFrame(summary_data)
detail_df = pd.DataFrame(detail_data).fillna(0)

print("=== [질문 2-1] 내부 유보금 vs 외부자본 비중 추이 (2020~2024) ===")
print(summary_df.to_string(index=False))
print("\n=== [질문 2-2] 외부자본 세부 항목별 비중 (%) ===")
print(detail_df.to_string(index=False))

# 2. 시각화 (누적 막대 그래프)
fig, ax = plt.subplots(figsize=(9, 5.5))

p1 = ax.bar(summary_df['연도'], summary_df['내부 유보금(%)'], 
            label='내부 유보금', color='#4C72B0', width=0.55)
p2 = ax.bar(summary_df['연도'], summary_df['외부자본 합계(%)'], 
            bottom=summary_df['내부 유보금(%)'], 
            label='외부자본 (은행·회사채·정책자금 등)', color='#DD8452', width=0.55)
p3 = ax.bar(summary_df['연도'], summary_df['기타(%)'], 
            bottom=summary_df['내부 유보금(%)'] + summary_df['외부자본 합계(%)'], 
            label='기타', color='#C0C0C0', width=0.55)

# 막대 안에 수치 표시
for i in range(len(summary_df)):
    in_val = summary_df.loc[i, '내부 유보금(%)']
    ex_val = summary_df.loc[i, '외부자본 합계(%)']
    
    ax.text(i, in_val / 2, f"{in_val}%", ha='center', va='center', 
            color='white', fontweight='bold', fontsize=10)
    ax.text(i, in_val + ex_val / 2, f"{ex_val}%", ha='center', va='center', 
            color='white', fontweight='bold', fontsize=10)

ax.set_ylabel('비중 (%)', fontsize=11)
ax.set_ylim(0, 110)
ax.set_title('중견기업 자금조달 비중: 내부 유보금 vs 외부자본 (2020~2024)', fontsize=13, pad=15)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.08), ncol=3, frameon=False)
plt.grid(axis='y', linestyle='--', alpha=0.4)
plt.tight_layout()
plt.show()