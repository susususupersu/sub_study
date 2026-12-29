# M1 · 중견기업의 산업과 규모

2020~2024년 KOSIS 중견기업 통계로 업종별 기업 수·고용·매출이 어떻게 바뀌었는지 살펴봤습니다. 사업계획을 세울 때 어느 업종과 규모 구간을 먼저 볼지 정하는 데 쓸 수 있습니다.

## 처음이라면

- **결과만 읽기**　[보고서 원문](../../outputs/M1_structure/reports/M1_structure_analysis_report.md) 첫 부분에 결론과 제안이 있습니다. 회의 자료로는 [PDF](../../outputs/M1_structure/reports/M1_structure_analysis_report.pdf)를 받으면 됩니다.
- **직접 비교하기**　아래 명령으로 앱을 열고 **요약 → 데이터 비교 → 보고서** 순서로 보세요. 예를 들어 **제조업 중분류 → 종사자 수**를 고르면 중분류별 추이와 변화가 나옵니다. 표는 CSV로 받을 수 있습니다.

## 대시보드 열기

Windows PowerShell에서 이 저장소의 최상위 폴더를 엽니다. 처음 한 번은 Python 3.13.8을 설치한 뒤 `.\scripts\setup.bat`을 실행합니다. 설치가 끝나면 아래 명령을 실행하고 터미널의 **Local URL**을 브라우저에서 엽니다.

```powershell
.\.venv\Scripts\python.exe -m streamlit run analysis/M1_structure/dashboard/app.py
```

앱은 저장된 분석 결과를 읽습니다. 처음 써 본다면 [자동차 제조업 고용 비교 예시](./dashboard/README.md#비교-예시)를 따라 CSV와 Q6 근거를 확인한 뒤 **보고서**를 열어보세요.

## 결과를 다시 만들거나 코드를 볼 때

| 필요한 것 | 위치 |
| --- | --- |
| 분석 질문, 분모, 결측 처리 | [EDA 계획](./eda_plan.md) · [처리 명세](./eda_spec.md) |
| 환경과 데이터 확인 | [setup/](./setup/) |
| 원본 정제 → 핵심 분석 | [preprocess.py](./preprocess.py) → [analysis.py](./analysis.py) |
| 화면 코드 | [dashboard/](./dashboard/) |
| 보조 표·그림, HTML·PDF 생성 | [reporting/](./reporting/README.md) |
| 표·그림과 개인 기여 | [결과표](../../outputs/M1_structure/tables/) · [그림](../../outputs/M1_structure/figures/) · [member_01](../../portfolio/member_01/) |

저장소 루트 PowerShell에서 실행합니다.

```powershell
.\.venv\Scripts\python.exe analysis/M1_structure/setup/check_data_status.py
.\.venv\Scripts\python.exe analysis/M1_structure/preprocess.py
.\.venv\Scripts\python.exe analysis/M1_structure/analysis.py
```

분석을 다시 하면 표·그림·Markdown 보고서와 member_01 자동 기록이 갱신됩니다. HTML·PDF가 필요하면 [내보내기 안내](./reporting/README.md)를 따릅니다. Q7 산업별 비중과 경제 기여율은 [비교 조건](../../data/reference/M1_structure/02_industry_denominator/source_card.md)에 맞는 자료가 추가로 필요합니다.

<details>
<summary>2026-12-26 첫 사용 흐름 검수</summary>

- member_01 요청으로 기본 메뉴를 16개에서 3개로 줄였습니다. Q1~Q8은 데이터 비교의 분석 주제에, 보조 분석과 검증은 보고서에 모았습니다.
- Edge에서 요약→제조업 비교→Q6 근거→보고서 순서로 실행했습니다. 1,440px과 390px 가로 넘침, 기존 경로 16개, 선택 가능한 질문 8개, 비교 CSV 5개, 최신 PDF 7쪽을 확인했습니다.
- 후속 검수에서 비교 범위·지표·기간·분류 복원, Q6 근거를 열고 비교로 돌아오는 브라우저 동선, 자동차 및 트레일러의 연도별 CSV와 공표값 일치를 확인했습니다.

</details>

<details>
<summary>2026-12-25 검수 기록</summary>

- `member_01` 요청에 따라 M1 전처리·핵심 분석·보조 표와 그림·보고서·포트폴리오를 재실행했습니다. 원본 25개 파일의 SHA-256은 전후 일치했습니다. V 검증은 통과 74건, 검토 메모 13건, 해당 없음 1건입니다.
- 계획의 Q1~Q8과 R1의 질문 원문 및 근거 파일, 질문별 제안과 후속 확인, 대표 결론 수치, README 내부 링크를 대조했습니다. 앱 16개 경로와 5개 범위의 비교 CSV, 자료 누락 및 이전 형식 안내를 재검수했습니다.
- 승인된 활동 범위에서 종합 화면의 검토 순서 번호가 숨는 문제와 인쇄 보고서의 불필요한 마지막 쪽을 수정했습니다. 최종 PDF 7쪽의 한글·그림·표·쪽 번호를 렌더링해서 확인했습니다.
- 독립 Edge에서 개요→Q8, 검토 과제 펼치기, 작업대의 제조업 중분류 전환을 실제 클릭으로 확인했습니다. 1,440px과 390px에서 페이지 가로 넘침이 없었고, 390px에서 비교 CSV 버튼까지 로드됨을 확인했습니다.
- 중앙 Manifest 조회 기준은 2026-12-25 21:45 KST의 v2.3 및 승인 증분 R1·R2입니다. R1 원문 SHA-256은 `f8291ddc9b4d6320d0ce236fbf3a66dd41e7521764aa340398b3f58b9687fb48`입니다. Q7 산업별 호환 분모와 전체 중견기업 부가가치 분자는 자료 확보가 필요한 과제로 남습니다.

</details>
