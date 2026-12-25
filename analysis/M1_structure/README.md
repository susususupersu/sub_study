# M1 분석 실행 안내

M1은 2020~2024년 중견기업 통계를 분석합니다. 질문·처리 기준은 [계획](./eda_plan.md)과 [명세](./eda_spec.md)을 먼저 확인합니다.

## 어디에서 시작하나요?

| 하려는 일 | 열거나 실행할 곳 |
| --- | --- |
| 분석 목적과 해석 기준 확인 | [EDA 계획](./eda_plan.md) → [구현·검증 명세](./eda_spec.md) |
| Python과 CSV 준비 상태 확인 | [환경 확인](./setup/check_environment.py) → [M1 데이터 현황](./setup/check_data_status.py) |
| 결과만 열람 | [독립 대시보드](./dashboard/README.md) 또는 [최종 보고서](../../outputs/M1_structure/reports/README.md) |
| 결과 재생성 | [전처리](./preprocess.py) → [핵심 분석](./analysis.py) → [필요한 보고 도구](./reporting/README.md) |
| 개인 기여 정리 | [member_01 포트폴리오](../../portfolio/member_01/README.md) |

```text
M1_structure/
├─ eda_plan.md / eda_spec.md       분석 질문과 실행·판정 기준
├─ setup/                        환경 및 자료 확인
├─ planning/                     질문 원문과 경영기획 제안 관리
├─ preprocess.py / analysis.py   정제 및 핵심 EDA 실행
├─ dashboard/                    앱과 질문·비교·조회 화면
│  ├─ views/                     전처리·보조 분석·보고서 화면
│  └─ archive/                   이전 화면 보관
└─ reporting/                    보고서 생성
   ├─ supplementary/            보조 표·그림 생성
   └─ export/                   HTML·PDF 내보내기
```

## 처음 실행할 때

저장소 루트 PowerShell에서 순서대로 실행합니다.

```powershell
uv run --no-sync python analysis\M1_structure\setup\check_environment.py
uv run --no-sync python analysis\M1_structure\setup\check_data_status.py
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
| Python 버전·필수 라이브러리 확인 | [`setup/check_environment.py`](./setup/check_environment.py) |
| M1 원본·정제본 및 Q7 자료 보유 현황 확인 | [`setup/check_data_status.py`](./setup/check_data_status.py) |
| 원본 CSV 정제 | `preprocess.py` |
| 정제 자료 검증·핵심 분석 | `analysis.py` |
| M1 주제별 대시보드 | [`dashboard/`](./dashboard/), [사용 안내](./dashboard/README.md) |
| 선택 보고서 표·그림·HTML·PDF | [`reporting/`](./reporting/) |
| EDA 계획에서 통합 질문·Q1~Q8 원문 읽기 | [`planning/question_plan.py`](./planning/question_plan.py) |
| 질문별 제안 및 종합 검토 순서 관리 | [`planning/management_actions.py`](./planning/management_actions.py) |

기본 분석에는 `preprocess.py`와 `analysis.py`만 실행하면 됩니다. 보조 산출물을 만들거나 보고서를 파일로 내보낼 때만 [`reporting 안내`](./reporting/README.md)를 확인합니다.

## Q7 외부 통계 확인

- 산업별 기업 수·고용 비교용 원본은 M1 담당자가 KOSIS에서 직접 내려받습니다. [DT_BR_A001](https://kosis.kr/statHtml/statHtml.do?orgId=142&tblId=DT_BR_A001&conn_path=I2)과 [DT_BR_A002](https://kosis.kr/statHtml/statHtml.do?orgId=142&tblId=DT_BR_A002)에서 전국·전체 기업체, 제공 연도, 업종 분류를 확인합니다. 고용은 같은 모집단과 분류를 쓰는 종사자 표 및 정의가 필요합니다.
- 원본과 표 설명은 [M1 외부자료 폴더](../../data/reference/M1_structure/02_industry_denominator/)에 보관합니다. `setup/check_data_status.py`에 파일이 표시된 뒤에도 모집단·기간·분류·단위 대조를 거쳐야 합니다. 현재 공표 요약표와 호환 조건은 [Q7 출처 카드](../../data/reference/M1_structure/02_industry_denominator/source_card.md)를 참고합니다.
- 산업별 중견기업 부가가치 기여율은 전체 중견기업을 포괄하는 부가가치 총액이 확인되기 전까지 보류합니다.

## 결과 위치

- 정제 CSV: [`data/processed/M1_structure/`](../../data/processed/M1_structure/)
- 표·검증: [`outputs/M1_structure/tables/`](../../outputs/M1_structure/tables/)
- 그림: [`outputs/M1_structure/figures/`](../../outputs/M1_structure/figures/)
- 보고서: [`outputs/M1_structure/reports/`](../../outputs/M1_structure/reports/)
- 포트폴리오: [`portfolio/member_01/`](../../portfolio/member_01/)

## 최종 검수 전 확인 기록

2026-12-25, `work/member-01` 작업본에서 Python 3.13.8로 환경 확인부터 정제·분석·내보내기까지 다시 실행했습니다.

| 항목 | 확인 결과 |
| --- | --- |
| 원본과 전처리 | KOSIS 표 11개 정제 완료. 원본 폴더 파일 25개는 실행 전후 SHA-256 일치. |
| 정합성 | 통과 74건, 검토 메모 13건, 해당 없음 1건. 공표 총계와 세부 합 차이는 [검증표](../../outputs/M1_structure/tables/V_data_validation.csv)에 남김. |
| 독립 앱과 근거 | AppTest 14개 경로, Q5 규모 기준 전환, Q7 공표치 표 실행 확인. Q1~Q8 질문 원문·상태·연결된 표와 그림을 대조함. |
| 보고서 | Markdown과 HTML의 질문·상태·Q7 수치 일치 확인. 같은 Markdown에서 PDF 5쪽 재생성. |

최종 검수에서는 브라우저 화면과 PDF의 페이지별 가독성을 확인합니다. AppTest 종료 시 Windows 임시 폴더 정리 권한 경고가 있었으며 화면 검증은 통과했습니다. Q7 산업별 비중과 부가가치 기여율은 [외부자료 확인 조건](../../data/reference/M1_structure/02_industry_denominator/source_card.md)을 충족할 때까지 보류입니다.

2026-12-25 계획·명세 보완 후 재검수에서 숙박음식업 영업이익의 2020→2024년 흑자 전환과 절대 변화 +1,026십억원을 원본과 대조했습니다. T2의 평균 업력 변화, T3의 규모별 구성비 변화, T7의 제조업 기본값 결측 보존·공표 합계 기준 구성비를 확인했습니다. 핵심 급변 후보 77건은 개선된 변화율 기준을 충족합니다. 정제·결과 CSV의 UTF-8-SIG 및 LF, Streamlit 14개 경로와 Q2·Q5 선택, 보고서 3형식 재생성을 확인했습니다. Q6의 외부 공표 근거는 [제조업 맥락 기록](../../data/reference/M1_structure/05_macro_context/macro_context_note.md)에서 확인합니다.

폴더 재구성 후 환경·정제·핵심 분석·보조 생성·HTML/PDF 내보내기와 포트폴리오 자동 갱신을 새 경로에서 재실행했습니다. README의 내부 링크, Streamlit 서버 응답과 14개 화면 실행을 확인했습니다. PDF는 5쪽 모두 렌더링하여 한글·표·그림·쪽 번호를 확인했습니다. 실제 Chrome 화면 조작은 연결 제한으로 확인하지 못했습니다.

### 2026-12-25 최종 검수

- `member_01` 요청에 따라 M1 전처리·핵심 분석·보조 표와 그림·보고서·포트폴리오를 재실행했습니다. 원본 25개 파일의 SHA-256은 전후 일치했습니다. V 검증은 통과 74건, 검토 메모 13건, 해당 없음 1건입니다.
- 계획의 Q1~Q8과 R1의 질문 원문 및 근거 파일, 질문별 제안과 후속 확인, 대표 결론 수치, README 내부 링크를 대조했습니다. 앱 16개 경로와 5개 범위의 비교 CSV, 자료 누락 및 이전 형식 안내를 재검수했습니다.
- 승인된 활동 범위에서 종합 화면의 검토 순서 번호가 숨는 문제와 인쇄 보고서의 불필요한 마지막 쪽을 수정했습니다. 최종 PDF 7쪽의 한글·그림·표·쪽 번호를 렌더링해서 확인했습니다.
- 독립 Edge에서 개요→Q8, 검토 과제 펼치기, 작업대의 제조업 중분류 전환을 실제 클릭으로 확인했습니다. 1,440px과 390px에서 페이지 가로 넘침이 없었고, 390px에서 비교 CSV 버튼까지 로드됨을 확인했습니다.
- 중앙 Manifest 조회 기준은 2026-12-25 21:45 KST의 v2.3 및 승인 증분 R1·R2입니다. R1 원문 SHA-256은 위 대시보드 안내의 중앙 Manifest 기록을 참고합니다. Q7 산업별 호환 분모와 전체 중견기업 부가가치 분자는 자료 확보가 필요한 과제로 남습니다.
