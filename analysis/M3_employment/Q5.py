# ============================================================
# Q5. 이직이 많은 업종과 이유는? 초임·성과보상 제도와 이직률은 관계가 있는가?
# 자료: KOSIS 2024년 중견기업 기본통계 (세부업종 12개)
# 실행: 이 파일을 그대로 실행 (같은 폴더의 common.py 필요)
#       그래프 창을 닫아야 다음 단계로 넘어감
# ============================================================
import pandas as pd                    # 표(엑셀)를 다루는 도구
import matplotlib.pyplot as plt        # 그래프를 그리는 도구

from common import (
    M3_avg_starting_salary,
    M3_turnover_status,
    M3_turnover_reasons,
    M3_reward_system,
)

# %% 데이터 읽기
salary = M3_avg_starting_salary()         # 초임(만원)
turnover = M3_turnover_status()           # 이직자 현황
leave_why = M3_turnover_reasons()         # 이직 원인(%)
reward = M3_reward_system()               # 성과보상 제도(%)


# %% 5-1. 이직이 많은 업종과 이유
rate = turnover["이직률 (%)|소계"]                          # 이직자 ÷ 전체 인력
first = leave_why[[c for c in leave_why.columns
                   if c.startswith("1순위") and "사례수" not in c]]   # 1순위 이유만
first.columns = [c.split("|")[1].replace(" (%)", "") for c in first.columns]

q5 = pd.DataFrame({
    "이직률(%)": rate,
    "이직자(명)": turnover["전체 (명)|소계"],
    "1위 이유": first.idxmax(axis=1),
    "1위 비율(%)": first.max(axis=1),
    # '개인사정'은 속사정을 알 수 없어서 빼고 본 1위도 확인
    "개인사정 제외 1위": first.drop(columns="개인사정").idxmax(axis=1),
    "그 비율(%)": first.drop(columns="개인사정").max(axis=1),
}).sort_values("이직률(%)", ascending=False)
print("\n[5] 업종별 이직률과 이유\n", q5)

rate.sort_values().plot(kind="barh", figsize=(9, 5))
plt.title("업종별 이직률(%)")
plt.ylabel("")
plt.tight_layout()
plt.show()


# %% 5-2. 초임·성과보상 제도와 이직률의 관계
# 주의: 이 12개 파일에는 '근속연수' 자료가 없어서, 장기근속은 직접 확인할 수 없음
relation = pd.DataFrame({
    "이직률": rate,
    "대졸초임": salary["전체|대졸 (만원)"],
    "고졸초임": salary["전체|고졸 (만원)"],
    "스톡옵션": reward["스톡옵션 (%)"],
    "직무발명제도": reward["직무발명제도 (%)"],
    "성과급": reward["성과급 (%)"],
    "해외연수/여행": reward["해외연수 또는 여행 (%)"],
    "승진": reward["승진 (%)"],
})
corr = relation.corr()["이직률"].drop("이직률")             # 각 항목과 이직률의 상관계수
print("\n[5] 이직률과의 상관계수 (음수 = 그 값이 큰 업종일수록 이직률이 낮음)")
print(corr.sort_values().round(2))

fig, axes = plt.subplots(1, 2, figsize=(13, 5))            # 그래프 2개를 나란히
for ax, col in zip(axes, ["대졸초임", "성과급"]):
    ax.scatter(relation[col], relation["이직률"])
    for name, row in relation.iterrows():
        ax.annotate(name, (row[col], row["이직률"]), fontsize=7)
    ax.set_xlabel(col + (" (만원)" if col == "대졸초임" else " 도입 비율(%)"))
    ax.set_ylabel("이직률(%)")
plt.tight_layout()
plt.show()


# %% 5-3. 확인: 이직률이 특히 높은 두 업종을 빼도 같은 결과가 나올까?
# 업종이 12개뿐이면 한두 업종이 상관계수를 크게 흔들 수 있어서 꼭 확인해야 함
without_two = relation.drop(["건설업", "기타 비제조업"])    # 두 업종 빼기
compare = pd.DataFrame({
    "12개 업종": corr,
    "10개 업종": without_two.corr()["이직률"].drop("이직률"),
})
print("\n[5] 건설업·기타 비제조업을 뺐을 때 상관계수 비교\n", compare.round(2))
