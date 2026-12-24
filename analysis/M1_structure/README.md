# M1 분석 실행 안내

M1은 2020~2024년 중견기업 통계를 분석합니다. 질문·처리 기준은 [계획](./eda_plan.md)과 [명세](./eda_spec.md)을 먼저 확인합니다.

## 처음 실행할 때

저장소 루트 PowerShell에서 순서대로 실행합니다.

```powershell
uv run --no-sync python analysis\M1_structure\preprocess.py
uv run --no-sync python analysis\M1_structure\analysis.py
```

- Python 기준은 3.13.8입니다. 환경은 `scripts\setup.bat`으로 준비합니다.
- `preprocess.py`는 정제 CSV를, `analysis.py`는 핵심 표·그림·보고자료와 member_01 자동 기록을 갱신합니다.
- 원본은 읽기만 합니다. PDF는 Chrome 또는 Edge가 설치된 경우에만 만듭니다.

## M1 대시보드만 열기

분석 결과가 이미 있으면 아래 명령만 실행합니다. 화면 코드는 이 M1 폴더에 있어 공용 `dashboard/` 코드를 수정하지 않습니다. M1 화면으로 바로 열리며 분석 코드나 포트폴리오 기록은 실행하지 않습니다. 결과가 아직 없다면 먼저 위의 전처리와 분석을 한 번 실행합니다.

```powershell
uv run --no-sync python -m streamlit run analysis\M1_structure\dashboard\app.py
```

## 스크립트 찾기

| 필요한 일 | 실행 파일 |
| --- | --- |
| 원본 CSV 정제 | `preprocess.py` |
| 정제 자료 검증·핵심 분석 | `analysis.py` |
| M1 주제별 대시보드 | [`dashboard/`](./dashboard/), [사용 안내](./dashboard/README.md) |
| 선택 보고서 표·그림·HTML·PDF | [`reporting/`](./reporting/) |

기본 분석에는 `preprocess.py`와 `analysis.py`만 실행하면 됩니다. 보조 산출물을 만들거나 보고서를 파일로 내보낼 때만 [`reporting 안내`](./reporting/README.md)를 확인합니다.

## 결과 위치

- 정제 CSV: [`data/processed/M1_structure/`](../../data/processed/M1_structure/)
- 표·검증: [`outputs/M1_structure/tables/`](../../outputs/M1_structure/tables/)
- 그림: [`outputs/M1_structure/figures/`](../../outputs/M1_structure/figures/)
- 보고서: [`outputs/M1_structure/reports/`](../../outputs/M1_structure/reports/)
- 포트폴리오: [`portfolio/member_01/`](../../portfolio/member_01/)
