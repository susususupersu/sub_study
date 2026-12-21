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

# 1. 데이터 불러오기
df = pd.read_csv(csv_path / "external_funding_difficulties.csv")

rank_row = df.iloc[0]   # 1순위 / 1+2순위
item_row = df.iloc[1]   # 세부 애로사항 항목명
total_row = df[df['특성별(1)'] == '전체'].iloc[0]

years = ['2020', '2021', '2022', '2023', '2024']
records = []

for year in years:
    year_cols = [c for c in df.columns if c == year or c.startswith(f"{year}.")]
    row_data = {'연도': year}
    
    for col in year_cols:
        rank = str(rank_row[col]).strip()
        item = str(item_row[col]).strip()
        val = float(total_row[col])
        
        # '1순위' 항목만 추출 (사례수, 기타, 없음 제외 또는 포함 선택 가능)
        if rank == '1순위' and '사례수' not in item:
            # 2022년부터 문구 변경된 항목 통일
            clean_item = item.replace(' (%)', '')
            if '연대보증 및 보증서' in clean_item:
                clean_item = '보증서 위주의 대출'
            row_data[clean_item] = val
            
    records.append(row_data)

res_df = pd.DataFrame(records).fillna(0).set_index('연도')
print("=== [질문 3] 중견기업 외부자금 조달 시 애로사항 (1순위 기준, %) ===")
print(res_df.to_string())

# 2. 시각화 (주요 상위 5개 항목 꺾은선 그래프)
top_items = ['금리상승', '복잡한 대출 심사', '매출액 위주의 한도사정', '추가 담보요구', '장기 차입의 어려움']
plot_cols = [c for c in top_items if c in res_df.columns]

plt.figure(figsize=(10, 5.5))
for col in plot_cols:
    plt.plot(res_df.index, res_df[col], marker='o', linewidth=2.2, label=col)
    # 수치 표시
    for x, y in zip(res_df.index, res_df[col]):
        if y >= 5.0:  # 5% 이상만 깔끔하게 표시
            plt.text(x, y + 1.2, f"{y}%", ha='center', fontsize=8.5)

plt.title('중견기업 대출 시 주요 애로사항 연도별 변화 (1순위, 2020~2024)', fontsize=13, pad=15)
plt.ylabel('비중 (%)', fontsize=11)
plt.ylim(0, 82)
plt.legend(loc='upper right', frameon=True)
plt.grid(axis='y', linestyle='--', alpha=0.4)
plt.tight_layout()
plt.show()