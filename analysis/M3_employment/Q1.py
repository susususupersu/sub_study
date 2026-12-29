# ============================================================
# Q1. 산업별 학력·직무·인력구성은 어떻게 다른가?
# 자료: KOSIS 2024년 중견기업 기본통계 (세부업종 12개)
# 실행: 이 파일을 그대로 실행 (같은 폴더의 common.py 필요)
#       그래프 창을 닫아야 다음 단계로 넘어감
# ============================================================
import pandas as pd                    # 표(엑셀)를 다루는 도구
import matplotlib.pyplot as plt        # 그래프를 그리는 도구

from common import (
    M3_workforce_status,
    M3_workforce_by_education,
    M3_workforce_by_job,
)

# %% 데이터 읽기
status = M3_workforce_status()            # 인력현황(정규직 등)
edu = M3_workforce_by_education()         # 학력별 인력
job = M3_workforce_by_job()               # 직무별 인력

jobs = ["사무관리직", "기술생산직", "영업마케팅직", "연구개발직", "기타"]
schools = ["석ㆍ박사", "전문학사ㆍ학사", "일반고졸", "직업계고졸"]


# %% 1. 산업별 학력 · 직무 · 인력구성 비교
# 업종마다 규모가 달라서 '명' 대신 '비율(%)'로 비교한다
edu_pct = pd.DataFrame()                                   # 빈 표 만들기
for s in schools:                                          # 학력을 하나씩
    edu_pct[s] = edu[f"전체|{s} (명)"] / edu["전체|전체 (명)"] * 100

job_pct = pd.DataFrame()
for j in jobs:                                             # 직무를 하나씩
    job_pct[j] = job[f"계|전체|{j} (명)"] / job["계|전체|전체 (명)"] * 100

regular_pct = status["전체 (명)|정규직"] / status["전체 (명)|소계"] * 100   # 정규직 비율

print("\n[1] 학력 구성(%)\n", edu_pct.round(1))
print("\n[1] 직무 구성(%)\n", job_pct.round(1))
print("\n[1] 정규직 비율(%)\n", regular_pct.round(1).sort_values(ascending=False))

for table, title in [(edu_pct, "업종별 학력 구성(%)"), (job_pct, "업종별 직무 구성(%)")]:
    table.plot(kind="barh", stacked=True, figsize=(10, 6))  # 가로 누적 막대
    plt.title(title)
    plt.ylabel("")
    plt.gca().invert_yaxis()                                # 표와 같은 순서로
    plt.legend(bbox_to_anchor=(1, 1))                       # 범례는 그래프 밖에
    plt.tight_layout()                                      # 글자가 잘리지 않게
    plt.show()
