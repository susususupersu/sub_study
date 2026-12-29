# ============================================================
# Q2. 어느 업종·직무에서 채용이 늘고 주는가? (2024 실적 → 2025 계획)
# 자료: KOSIS 2024년 중견기업 기본통계 (세부업종 12개)
# 실행: 이 파일을 그대로 실행 (같은 폴더의 common.py 필요)
#       그래프 창을 닫아야 다음 단계로 넘어감
# ============================================================
import pandas as pd                    # 표(엑셀)를 다루는 도구
import matplotlib.pyplot as plt        # 그래프를 그리는 도구

from common import (
    M3_hiring_by_job,
    M3_hiring_and_plan,
)

# %% 데이터 읽기
hire = M3_hiring_by_job()                 # 2024 직무별 채용(명)
plan = M3_hiring_and_plan()               # 채용 계획(명)

jobs = ["사무관리직", "기술생산직", "영업마케팅직", "연구개발직", "기타"]


# %% 2. 어느 업종·직무에서 채용이 늘고 주는가 (2024 실적 → 2025 계획)
actual = pd.DataFrame({j: hire[f"계|전체|{j} (명)"] for j in jobs})     # 2024 실적
next_year = pd.DataFrame({j: plan[f"익년 계획|전체|{j} (명)"] for j in jobs})  # 2025 계획
change = next_year - actual                                # 계획 - 실적 (+면 증가)

industry_change = pd.DataFrame({
    "2024실적": actual.sum(axis=1),                        # 가로로 더하기
    "2025계획": next_year.sum(axis=1),
})
industry_change["증감"] = industry_change["2025계획"] - industry_change["2024실적"]
industry_change["증감률(%)"] = industry_change["증감"] / industry_change["2024실적"] * 100

job_change = pd.DataFrame({
    "2024실적": actual.sum(),                              # 세로로 더하기
    "2025계획": next_year.sum(),
})
job_change["증감률(%)"] = (job_change["2025계획"] / job_change["2024실적"] - 1) * 100

print("\n[2] 업종별 채용 증감\n", industry_change.sort_values("증감률(%)", ascending=False).round(1))
print("\n[2] 직무별 채용 증감\n", job_change.round(1))
print("\n[2] 업종×직무 증감 인원(명)\n", change.astype(int))

industry_change["증감률(%)"].sort_values().plot(kind="barh", figsize=(9, 5))
plt.title("업종별: 2024 채용실적 대비 2025 계획 증감률(%)")
plt.ylabel("")
plt.axvline(0, color="black")                              # 0 기준선
plt.tight_layout()
plt.show()
