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
df = pd.read_csv(csv_path / "external_loan_experience.csv")

# '특성별(1)' 컬럼에서 '매출'이 포함된 행 필터링
sales_df = df[df['특성별(1)'].astype(str).str.contains('매출', na=False)].copy()

if sales_df.empty:
    print("현재 CSV의 '특성별(1)' 고유값:", df['특성별(1)'].dropna().unique())
    print("매출액 구간 행이 확인되지 않습니다. 다른 파일의 구분을 확인해 주세요.")
else:
    # 2024년 기준 매출액 구간별 대출 경험 비율 추출
    plot_df = pd.DataFrame({
        '매출액 구간': sales_df['특성별(2)'].values,
        '담보대출(%)': pd.to_numeric(sales_df['2024.1'], errors='coerce').values,
        '신용대출(%)': pd.to_numeric(sales_df['2024.2'], errors='coerce').values,
        '보증대출(%)': pd.to_numeric(sales_df['2024.3'], errors='coerce').values,
        '대출 없음(%)': pd.to_numeric(sales_df['2024.4'], errors='coerce').values
    })
    plot_df['대출 경험 있음(%)'] = (100 - plot_df['대출 없음(%)']).round(1)
    
    print("=== [질문 5] 2024년 매출액 구간별 외부 대출 경험 비율 ===")
    print(plot_df.to_string(index=False))

    # 2. 시각화
    x = range(len(plot_df))
    plt.figure(figsize=(10, 5.5))
    plt.plot(x, plot_df['대출 경험 있음(%)'], marker='o', linewidth=2.5, label='전체 대출 경험(%)', color='#2B5C8F')
    plt.plot(x, plot_df['담보대출(%)'], marker='s', linestyle='--', label='담보대출(%)', color='#DD8452')
    plt.plot(x, plot_df['신용대출(%)'], marker='^', linestyle='--', label='신용대출(%)', color='#55A868')
    plt.plot(x, plot_df['보증대출(%)'], marker='d', linestyle='--', label='보증대출(%)', color='#C44E52')

    plt.xticks(x, plot_df['매출액 구간'], rotation=20)
    plt.ylabel('비율 (%)', fontsize=11)
    plt.title('매출액 구간별 외부 대출 경험 비율 (2024년 기준)', fontsize=13, pad=15)
    plt.legend(frameon=True)
    plt.grid(axis='y', linestyle='--', alpha=0.4)
    plt.tight_layout()
    plt.show()