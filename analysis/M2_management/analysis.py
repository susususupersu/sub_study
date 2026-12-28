# 실행 방법: uv run python -m  M2_management.analysis
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
import seaborn as sns
from scipy import stats
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import mean_squared_error, r2_score

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from M2_management.repository import M2_mid_firm_consignment

# M2 전처리 데이터 경로의 수·위탁 거래 CSV를 읽고 분석용 복사본을 만듭니다.
df = M2_mid_firm_consignment().copy()

# -----------------------------------------------------------------------------
# 1. 기초통계 설정
# -----------------------------------------------------------------------------
# [데이터 구조]
# - 행·열 개수, 컬럼명, 자료형을 확인합니다.
# print(df.shape) # 181행, 56컬럼
# print(df.columns.tolist())
# print(df.info())
# 범주형: status, sub_status
# 수치형: cr_coop_act_사례수(개), cr_coop_act_전체활동률(%), 이하생략

# - 연도 범위와 status·sub_status의 분류값을 확인합니다.
print(df[["status","sub_status"]])
print(df["status"].value_counts())
# 총 180행, 세부업종별, 종사자수별, 매출규모별, 업력별, 매출유형별, 기업유형별, 수출여부별, 상장별, 업종별
print(df["sub_status"].value_counts())


# - 연도 × status × sub_status 조합이 중복되는지 확인합니다.
print(df[["연도","status","sub_status"]].duplicated().sum()) # 총 0개, 연도, 세부 구분 상 중복되는 값 없음.


# [데이터 품질]
# - 컬럼별 결측치와 결측 표기 방식을 확인합니다. 정의서상 원본 '-'는 NaN입니다.
# - 숫자형 지표의 기술통계(개수, 평균, 표준편차, 중앙값, 최솟값, 최댓값)를 확인합니다.
# - 사례수(개), 비율(%), 기간(일), 거래금액(백만원)을 구분해 요약합니다.
# - 비율의 단순 평균은 전체 비율과 다를 수 있으므로 사례수와 분모 기준을 함께 확인합니다.
# - 활동유형·불공정유형은 중복 응답이므로 세부 비율 합이 100%인지 평가하지 않습니다.
#
# [비교 기준]
# - 우선 전체 요약을 확인한 뒤, 비교 가능한 status·sub_status와 연도만 골라 분석합니다.
# - 분류·조사 대상·단위가 다르면 직접 비교하거나 합산하지 않습니다.

# -----------------------------------------------------------------------------
# 2. 핵심 분석 질문 설정
# -----------------------------------------------------------------------------
# 중견기업의 수·위탁 거래 과정에서 어떤 자금·결제 관련 문제가 나타나며,
# 금융회사는 어떤 상품과 서비스로 이를 해결할 수 있는가?
#
# 초기 가설을 분석 방향으로 사용하되, 통계 결과만으로 금융 수요나 인과관계를
# 확정하지 않습니다. 관찰된 현상과 추가 검증이 필요한 가설을 구분해 기록합니다.

# -----------------------------------------------------------------------------
# 3. 세부 질문 설정
# -----------------------------------------------------------------------------
# [H1. 결제 구조와 운전자금 부담 가능성]
# - 수탁기업 협력사 평균 결제기간은 연도 및 비교 가능한 기업 구분별로 어떻게 다른가?
# - 현금·어음대체 결제·어음 비중은 어떻게 나타나며, 연도별 변화가 있는가?
# - 결제기간이 길거나 어음 비중이 높은 집단이 있는가?
# - 이 지표만으로 자금난이나 조기결제 수요를 단정하지 말고 추가 자료 필요성을 적습니다.
# 관련 컬럼: ce_pay_days_평균결제기간(일), ce_pay_days_결제수단_* (%), 사례수(개)
#
# [H2. 납품단가 인하와 거래 위험]
# - 납품단가 인하 요구 경험률은 연도 및 비교 가능한 기업 구분별로 어떻게 다른가?
# - 인하 요구 경험이 있는 기업에서 평균 인하율 구간 비중은 어떻게 나타나는가?
# - 주거래 위탁기업과의 불공정 거래 경험률 및 유형별 비중은 무엇이 두드러지는가?
# - 인하 요구와 불공정 거래가 함께 높게 나타나는 집단이 있는지 탐색하되 인과로 해석하지 않습니다.
# 관련 컬럼: mc_cut_exp_rate_*, main_consignor_unfair_trade_exp_*
#
# [H3. 거래 구조와 상생협력]
# - 하도급 거래 단계별 비중과 위탁기업 유형별 거래금액은 어떻게 나타나는가?
# - 수탁기업 수와 거래금액은 거래 상대 기업 유형별로 어떤 차이가 있는가?
# - 동반성장·상생협력 활동 중 참여 비중이 높은 항목은 무엇인가?
# - 상생협력 지표와 결제 관련 지표를 나란히 볼 수 있는 공통 연도·분류 기준이 있는가?
# 관련 컬럼: consignment_transcation_*, consignor_status_*, subcontract_status_*, cr_coop_act_*
#
# [결과 정리]
# - 각 질문마다 사용 컬럼, 비교 기준, 요약 통계·시각화, 관찰 결과, 한계를 기록합니다.
# - 집계표의 비교 결과를 개별 기업의 특성이나 금융상품 수요로 일반화하지 않습니다.


# 안녕하세요