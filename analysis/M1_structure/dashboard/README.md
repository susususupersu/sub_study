# M1 대시보드 사용법

[앱 실행 방법](../README.md#대시보드-열기) · [바로 읽는 보고서](../../../outputs/M1_structure/reports/M1_structure_analysis_report.md)

| 메뉴 | 할 수 있는 일 |
| --- | --- |
| **요약** | 최근 공표값과 첫해 대비 변화, 눈에 띈 업종·규모 차이를 봅니다. |
| **데이터 비교** | **수치 비교**에서 범위·지표·기간을 골라 CSV를 받습니다. **분석 주제**에서는 Q1~Q8의 표·그래프를 찾아봅니다. |
| **보고서** | PDF를 받거나 화면에서 읽습니다. 보조 분석과 전처리 검증도 이곳에서 엽니다. |

## 비교 예시

유효한 변화 값이 두 개 이상이면 연도별 추이 옆에 시작·종료 연도의 변화량 순위가 나옵니다.

1. **데이터 비교 → 수치 비교**에서 **제조업 중분류**와 **종사자 수**를 고릅니다.
2. 관심 있는 중분류를 최대 5개 선택합니다. 추이와 시작·종료 값을 보고 **현재 비교 CSV 받기**를 누릅니다. CSV에는 단위와 출처가 함께 들어갑니다.
3. 구성비가 필요하면 종사자 수 비중 같은 지표를 선택합니다. 두 연도의 비중 차이는 퍼센트포인트(%p)입니다.
4. 지표의 배경을 보려면 **분석 주제 → Q6. 제조업 중분류**를 고릅니다. 근거 표와 그래프 아래 **한계, 제안, 출처**를 펼쳐 확인할 수 있습니다.

처음 확인할 때는 **자동차 및 트레일러**만 선택해 보세요. 종사자 수는 2020년 93,264명에서 2024년 96,758명으로 3,494명 늘었습니다. **연도별 그래프 데이터 CSV 받기**를 누르면 중간 연도까지 5개 행을 받을 수 있습니다. Q6에서 근거를 확인한 뒤 수치 비교로 돌아오면 같은 조건이 복원됩니다. 회의에서 이 수치를 활용하려면 같은 기간 사내 자동차 관련 사업부의 인원과 생산량을 대조해 보세요. 업종 공표치만으로 개별 사업부의 채용 수요를 판단할 수는 없습니다.

## 화면 코드

- [app.py](./app.py)는 메뉴, [comparison_workspace.py](./comparison_workspace.py)는 수치 비교, [question_pages.py](./question_pages.py)는 주제별 화면입니다.
- [views/](./views/)는 보고서와 보조 화면, [archive/](./archive/)는 이전 화면입니다. 예전에 공유한 `/q1`~`/q8`과 `/lookup` 주소도 열 수 있습니다.

## 화면 구성 참고

핵심 수치에서 추이·순위로 이어지는 배치, 그래프와 연결된 조건 선택, 필터 결과를 CSV로 가져가는 흐름을 참고했습니다. [Streamlit Uber Pickups](https://github.com/streamlit/demo-uber-nyc-pickups) · [Sales Analytics Dashboard](https://github.com/mooceanstudio/streamlit-sales-dashboard) · [Transaction Dashboard](https://github.com/AvazAsgarov/streamlit-transaction-dashboard)
