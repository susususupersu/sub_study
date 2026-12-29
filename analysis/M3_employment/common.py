# ============================================================
# M3 고용·인재 분석 공통 코드 (Q1.py ~ Q5.py 가 가져다 씀)
# 하는 일: 한글 글꼴 설정 + 엑셀 12개를 읽는 함수
# 이 파일은 직접 실행하지 않고, 같은 폴더의 Q1.py ~ Q5.py 를 실행
# ============================================================
# & "c:\HD\sub_study\.venv\Scripts\python.exe" "c:\HD\sub_study\analysis\M3_employment\Q1.py"  뒤에 Q번호만 바꾸면 실행하면 됨 (powershell)

import io                              # 파일을 메모리에 잠깐 만들 때 쓰는 도구
import re                              # 글자 속에서 특정 모양을 찾아 바꾸는 도구
from pathlib import Path               # 파일 위치를 다루는 도구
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

# 원본 엑셀 폴더: 이 파일 위치에서 프로젝트 폴더(sub_study)를 찾아 정한다
DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "original" / "M3_employment" / "csv_xlsx"


def open_excel(filename):
    """엑셀을 열어서 첫 번째 시트를 표로 돌려준다"""
    try:
        return pd.read_excel(DATA_DIR / filename, header=None)  # 보통은 이걸로 열림
    except Exception:
        # hiring_difficulties.xlsx 처럼 '서식 정보' 때문에 안 열리는 파일용
        # → 글자색 같은 서식 번호만 지우고 다시 연다 (숫자와 글자는 그대로)
        old = zipfile.ZipFile(DATA_DIR / filename)           # 원본 열기
        memory = io.BytesIO()                            # 메모리에 새 파일 만들기
        with zipfile.ZipFile(memory, "w") as new:
            for name in old.namelist():                  # 안에 든 파일을 하나씩
                content = old.read(name)
                if name.startswith("xl/worksheets/"):    # 시트 파일이면 서식 번호 삭제
                    content = re.sub(rb'(<(?:x:)?c [^>]*?) s="\d+"', rb"\1", content)
                new.writestr(name, content)
        return pd.read_excel(memory, header=None)


def read_table(filename):
    """KOSIS 표를 '업종 이름이 왼쪽, 항목 이름이 위'인 깔끔한 표로 만든다 (숫자가 아닌 값은 결측 NaN)"""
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


# 데이터 읽는 함수: 모두 세부업종 12개의 표를 돌려준다
def M3_workforce_status():
    """인력현황(정규직 등)"""
    return by_industry(read_table("workforce_status.xlsx"))


def M3_workforce_by_education():
    """학력별 인력"""
    return by_industry(read_table("workforce_by_education.xlsx"))


def M3_workforce_by_job():
    """직무별 인력"""
    return by_industry(read_table("workforce_by_job.xlsx"))


def M3_hiring_by_job():
    """2024 직무별 채용(명)"""
    return by_industry(read_table("hiring_by_job.xlsx"))


def M3_hiring_and_plan():
    """채용 계획(명)"""
    return by_industry(read_table("hiring_and_plan.xlsx"))


def M3_youth_hiring():
    """청년 채용(명)"""
    return by_industry(read_table("youth_hiring.xlsx"))


def M3_avg_starting_salary():
    """초임(만원)"""
    return by_industry(read_table("avg_starting_salary.xlsx"))


def M3_hiring_reasons():
    """신규채용 사유(%)"""
    return by_industry(read_table("hiring_reasons.xlsx"))


def M3_hiring_difficulties():
    """채용 애로사항(%)"""
    return by_industry(read_table("hiring_difficulties.xlsx"))


def M3_turnover_status():
    """이직자 현황"""
    return by_industry(read_table("turnover_status.xlsx"))


def M3_turnover_reasons():
    """이직 원인(%)"""
    return by_industry(read_table("turnover_reasons.xlsx"))


def M3_reward_system():
    """성과보상 제도(%)"""
    return by_industry(read_table("reward_system.xlsx"))
