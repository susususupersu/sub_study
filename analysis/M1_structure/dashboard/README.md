# M1 전용 다중 페이지 대시보드

이 앱은 **M1 결과를 주제별 메뉴로 나눠 보는 독립 Streamlit 앱**입니다. 팀 공용 앱 [`dashboard/app.py`](../../../dashboard/app.py)와 코드는 분리되어 있습니다.

## 실행

저장소 루트 PowerShell에서 실행합니다.

```powershell
uv run --no-sync python -m streamlit run analysis\M1_structure\dashboard\app.py
```

대시보드가 기존 결과를 읽을 뿐 분석은 실행하지 않습니다. 결과 파일이 없다면 먼저 `preprocess.py`와 `analysis.py`를 실행합니다. 앱의 모든 메뉴는 같은 Streamlit 서버와 포트를 사용합니다.

## 메뉴

| 화면 | 내용 |
| --- | --- |
| 첫 화면 | 자료·산출물 개수와 연도별 기초통계 |
| 데이터·전처리 | 원본↔정제 파일 현황과 검증 결과. 파일을 수정하지 않음 |
| 산업별 구조 | Q2~Q4: 산업 분포·비중·변화 |
| 규모와 업력 | Q5·S1: 규모·업력별 구성 |
| 판정기준과 변화 | S2~S4: 판정기준별 구성·기업 수 변화·급변 후보 |
| 제조업 | Q6: 제조업 중분류 구조 |
| 기술통계와 집중도 | 선택 보조표 D1~D4, 그림 F8~F10 |
| 보고서와 해석 범위 | 질문별 산출물 연결, 보고서 자료, 결론의 한계 |

## 분석·통합 앱과의 구분

- 실제 전처리는 `analysis\M1_structure\preprocess.py`, 핵심 분석은 `analysis\M1_structure\analysis.py`가 담당합니다.
- 이 앱은 `outputs\M1_structure\`의 결과를 읽기 전용으로 표시합니다. 원본·정제 자료를 바꾸거나 포트폴리오를 갱신하지 않습니다.
- `dashboard\pages\M1_structure.py`는 팀 통합 앱용으로 별도 유지합니다. 이 앱의 화면을 바꿔도 공용 대시보드 화면에는 영향이 없습니다.
- 전처리·핵심 결과와 선택 보조 결과는 서로 다른 스크립트에서 생성되므로, 보조 D 표·F8~F10이 없으면 해당 메뉴에 파일 누락 안내가 표시됩니다.
