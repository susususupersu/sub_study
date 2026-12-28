import os   # 파일 경로를 다루는 모듈
import numpy as np   # 수치 계산 라이브러리
import pandas as pd   # 표 데이터 라이브러리
import matplotlib.pyplot as plt   # 그래프 라이브러리
import koreanize_matplotlib   # 그래프에 한글 글꼴 적용
plt.rcParams["axes.unicode_minus"] = False   # 음수 기호(−)가 글꼴에 없어 깨지는 것을 막는다
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_predict, GridSearchCV   # 데이터 분할 · 교차 검증 · 탐색 도구
from sklearn.linear_model import LinearRegression, LogisticRegression   # 선형 모델
from sklearn.preprocessing import StandardScaler, OneHotEncoder   # 전처리 변환기
from sklearn.impute import SimpleImputer   # 결측값 대치기
from sklearn.compose import make_column_transformer   # 열별 변환 결합 도구
from sklearn.pipeline import make_pipeline   # 파이프라인 생성 함수
from sklearn.metrics import f1_score, recall_score, precision_score, accuracy_score, ConfusionMatrixDisplay   # 평가 지표 함수

print("분석에 필요한 패키지 설치 및 임포트 완료")
