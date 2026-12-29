# ============================================================
# 중견기업 고용·인재 분석 (KOSIS 2024년 중견기업 기본통계)
# 사용법: 엑셀 12개와 이 파일을 같은 폴더에 두고 위에서부터 실행
#         '# %%' 는 코드를 나누는 칸막이 (코랩에서는 칸마다 하나씩 붙여넣기)
# 한글이 그래프에서 깨지면(코랩) 먼저 실행:  !pip install koreanize-matplotlib
# ============================================================

# %% 0. 준비
import io                              # 파일을 메모리에 잠깐 만들 때 쓰는 도구
import re                              # 글자 속에서 특정 모양을 찾아 바꾸는 도구
import zipfile                         # xlsx는 사실 압축파일이라 열어볼 때 필요
import pandas as pd                    # 표(엑셀)를 다루는 도구
import matplotlib.pyplot as plt        # 그래프를 그리는 도구
import platform                        # 내 컴퓨터가 윈도우인지 맥인지 확인

try:                                   # 일단 시도해 보고
    import koreanize_matplotlib        # 설치돼 있으면 한글 글꼴 자동 설정
except ImportError:                    # 설치가 안 돼 있으면
    if platform.system() == "Windows":
        plt.rcParams["font.family"] = "Malgun Gothic"    # 윈도우 한글 글꼴
    elif platform.system() == "Darwin":
        plt.rcParams["font.family"] = "AppleGothic"      # 맥 한글 글꼴

plt.rcParams["axes.unicode_minus"] = False   # 마이너스(-) 기호 깨짐 방지
pd.set_option("display.width", 200)          # 출력할 때 한 줄을 넓게
pd.set_option("display.max_columns", 30)     # 열을 생략하지 않고 보여주기

import os                                   # 폴더 위치를 다루는 도구를 가져오기

if "__file__" in globals():                 # 파이썬 파일로 실행한 경우라면
    # 프로젝트 폴더(sub_study)를 찾아 원본 엑셀이 있는 폴더로 이동
    project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    os.chdir(os.path.join(project_dir, "data", "original", "M3_employment", "csv_xlsx"))


# %% 0-1. 엑셀 읽는 함수 만들기 (12개 파일이 모양이 비슷해서 한 번만 만들면 됨)
def open_excel(filename):
    """엑셀을 열어서 첫 번째 시트를 표로 돌려준다"""
    try:
        return pd.read_excel(filename, header=None)      # 보통은 이걸로 열림
    except Exception:
        # hiring_difficulties.xlsx 처럼 '서식 정보' 때문에 안 열리는 파일용
        # → 글자색 같은 서식 번호만 지우고 다시 연다 (숫자와 글자는 그대로)
        old = zipfile.ZipFile(filename)                  # 원본 열기
        memory = io.BytesIO()                            # 메모리에 새 파일 만들기
        with zipfile.ZipFile(memory, "w") as new:
            for name in old.namelist():                  # 안에 든 파일을 하나씩
                content = old.read(name)
                if name.startswith("xl/worksheets/"):    # 시트 파일이면 서식 번호 삭제
                    content = re.sub(rb'(<(?:x:)?c [^>]*?) s="\d+"', rb"\1", content)
                new.writestr(name, content)
        return pd.read_excel(memory, header=None)


def read_table(filename):
    """KOSIS 표를 '업종 이름이 왼쪽, 항목 이름이 위'인 깔끔한 표로 만든다"""
    raw = open_excel(filename)
    start = raw.index[raw[0] == "전체"][0]        # '전체'라고 적힌 줄부터가 진짜 숫자

    # 제목이 여러 줄이라 '|' 로 이어 붙여 한 줄로 만든다 (0번 줄은 연도라서 제외)
    header = raw.iloc[1:start, 2:].ffill(axis=1)  # 합쳐진 칸은 왼쪽 값으로 채움
    columns = []
    for c in header.columns:
        parts = header[c].dropna().astype(str)    # 빈칸 빼고 글자로
        columns.append("|".join(parts))

    data = raw.iloc[start:].copy()                # 숫자 부분만 복사
    data[0] = data[0].replace("", pd.NA).ffill()  # 빈 구분칸은 윗칸 이름으로 채움

    table = data.iloc[:, 2:].apply(pd.to_numeric, errors="coerce")  # 숫자로 바꾸기
    table.columns = columns
    table.index = pd.MultiIndex.from_arrays([data[0], data[1]], names=["구분", "항목"])
    return table


def by_industry(table):
    """'세부업종별' 12개 업종만 골라낸다"""
    return table.loc["세부업종별"]


# %% 0-2. 12개 파일 읽기
status = by_industry(read_table("workforce_status.xlsx"))         # 인력현황(정규직 등)
edu = by_industry(read_table("workforce_by_education.xlsx"))      # 학력별 인력
job = by_industry(read_table("workforce_by_job.xlsx"))            # 직무별 인력
hire = by_industry(read_table("hiring_by_job.xlsx"))              # 2024 직무별 채용
plan = by_industry(read_table("hiring_and_plan.xlsx"))            # 채용 계획
youth = by_industry(read_table("youth_hiring.xlsx"))              # 청년 채용
salary = by_industry(read_table("avg_starting_salary.xlsx"))      # 초임
reason = by_industry(read_table("hiring_reasons.xlsx"))           # 신규채용 사유
difficulty = by_industry(read_table("hiring_difficulties.xlsx"))  # 채용 애로사항
turnover = by_industry(read_table("turnover_status.xlsx"))        # 이직자 현황
leave_why = by_industry(read_table("turnover_reasons.xlsx"))      # 이직 원인
reward = by_industry(read_table("reward_system.xlsx"))            # 성과보상 제도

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


# %% 4. 신규 채용 이유와 애로사항
def clean(table):
    """'사례수' 열을 빼고 비율(%) 열만 남긴다"""
    result = table.drop(columns=[c for c in table.columns if "사례수" in c])
    result.columns = [c.replace(" (%)", "") for c in result.columns]
    return result


reason_pct = clean(reason)
difficulty_pct = clean(difficulty)
print("\n[4] 신규채용 이유(%)\n", reason_pct)
print("\n[4] 채용 애로사항(%)\n", difficulty_pct)

# '이직자 발생'이 너무 커서, 그다음 이유도 따로 확인
others = reason_pct.drop(columns="이직자 발생")
print("\n[4] 이직자 발생을 뺀 1위 채용 이유\n",
      pd.DataFrame({"이유": others.idxmax(axis=1), "비율(%)": others.max(axis=1)}))
print("\n[4] 업종별 1위 애로사항\n",
      pd.DataFrame({"애로사항": difficulty_pct.idxmax(axis=1),
                    "비율(%)": difficulty_pct.max(axis=1)}))

difficulty_pct.plot(kind="barh", stacked=True, figsize=(11, 6))
plt.title("업종별 채용 애로사항(%)")
plt.ylabel("")
plt.gca().invert_yaxis()
plt.legend(bbox_to_anchor=(1, 1))
plt.tight_layout()
plt.show()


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
