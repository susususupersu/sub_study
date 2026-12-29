# ============================================================
# Q3. 청년채용 비중과 초임은 관계가 있는가?
# 자료: KOSIS 2024년 중견기업 기본통계 (세부업종 12개)
# 실행: 이 파일을 그대로 실행 (같은 폴더의 common.py 필요)
#       그래프 창을 닫아야 다음 단계로 넘어감
# ============================================================
import pandas as pd                    # 표(엑셀)를 다루는 도구
import matplotlib.pyplot as plt        # 그래프를 그리는 도구

from common import (
    M3_hiring_by_job,
    M3_youth_hiring,
    M3_avg_starting_salary,
)

# %% 데이터 읽기
hire = M3_hiring_by_job()                 # 2024 직무별 채용(명)
youth = M3_youth_hiring()                 # 청년 채용(명)
salary = M3_avg_starting_salary()         # 초임(만원)


# %% 3. 청년채용 비중과 초임의 관계
q3 = pd.DataFrame({
    "청년비중(%)": youth["합계 (명)"] / hire["계|전체|전체 (명)"] * 100,  # 청년 ÷ 전체 채용
    "대졸초임": salary["전체|대졸 (만원)"],
    "고졸초임": salary["전체|고졸 (만원)"],
})
total_youth = youth["합계 (명)"].sum() / hire["계|전체|전체 (명)"].sum() * 100

print(f"\n[3] 12개 업종 전체 청년채용 비중: {total_youth:.1f}%")
print(q3.sort_values("청년비중(%)", ascending=False).round(1))

# 상관계수: -1 ~ 1 사이. 0에 가까우면 관계 없음
# 업종이 12개뿐이라 크기가 약 0.58 이상은 돼야 '우연은 아닐 수 있다'고 봄
print("\n청년비중과 초임의 상관계수\n", q3.corr()["청년비중(%)"].round(2))

plt.figure(figsize=(9, 6))
plt.scatter(q3["대졸초임"], q3["청년비중(%)"])             # 점 그래프
for name, row in q3.iterrows():                            # 점마다 업종 이름 붙이기
    plt.annotate(name, (row["대졸초임"], row["청년비중(%)"]), fontsize=8)
plt.xlabel("대졸 초임(만원)")
plt.ylabel("청년채용 비중(%)")
plt.title("초임과 청년채용 비중")
plt.tight_layout()
plt.show()
