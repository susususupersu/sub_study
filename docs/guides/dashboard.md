# Dashboard 사용

## 실행
```powershell
.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py
```

## 구성
- 통합 홈: 팀원 6명, 원본 CSV 수, 정제 CSV 수, 직무별 페이지 진입
- 직무별 6개 페이지: 본인 `data/processed/NN_domain/`의 CSV 미리보기, 행·열 수, 숫자 열 기초 통계, 연도 열이 있으면 간단한 추세 그래프

실제 정제 CSV가 없으면 안내 문구가 표시됩니다. 실제 통계값이나 KPI를 임의로 생성하지 않습니다.

Dashboard는 분석 결과를 보여주는 도구이며 데이터의 모집단·단위·분류·이용조건 적합성을 자동 승인하지 않습니다. 해석과 비교 가능성은 분석자가 확인해야 합니다.
