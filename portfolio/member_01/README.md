# M1 | 경영기획·기업구조 포트폴리오

중견기업 통계를 산업·규모·업력별로 비교해 경영기획에 필요한 구조 변화와 근거의 범위를 정리합니다. 기업별 자료가 아닌 집계 통계이므로 기업 단위 이동이나 인과관계는 주장하지 않습니다.

## 파일 사용 순서

| 하려는 일 | 열 파일 | 갱신 방식 |
| --- | --- | --- |
| 분석 결과와 근거 확인 | [프로젝트 근거](./project_evidence.md) · [최종 보고서](../../outputs/M1_structure/reports/README.md) | 분석 실행으로 갱신 |
| 내가 작성한 커밋 확인 | [활동 로그](./activity_log.csv) | 본인 브랜치의 Git 기록에서 갱신 |
| 판단·디버깅·학습 내용 기록 | [작업·회고 기록](./writing/contribution_notes.md) | 직접 작성 |
| 면접 설명이나 공개용 포트폴리오 준비 | [포트폴리오 템플릿](./writing/template.md) | 복사해 직접 작성 |

`writing/`에는 직접 작성하는 자료를 둡니다. 자동으로 만들어지는 `project_evidence.md`와 `activity_log.csv`는 분석 스크립트에서 사용하는 경로에 있습니다.

```text
member_01/
├─ README.md               개인 작업대 안내와 기여 링크
├─ project_evidence.md     분석 실행으로 갱신되는 자료·산출물 근거
├─ activity_log.csv        Git 작성자 기준 활동 기록
└─ writing/                직접 작성하는 회고와 포트폴리오 템플릿
```

발표나 면접 설명은 최종 보고서의 **최종 결론과 경영기획 제안**에서 시작합니다. 주장에 사용한 질문 번호를 `project_evidence.md`의 질문별 결과표와 연결하고, 직접 기여한 결정·수정·검수는 `writing/contribution_notes.md`에 기록합니다.

## 기여 근거

| 역량 | 실제 작업 근거 |
| --- | --- |
| 분석 범위 설계 | [분석 계획](../../analysis/M1_structure/eda_plan.md), [처리·검증 명세](../../analysis/M1_structure/eda_spec.md) |
| 구조 비교·해석 | [분석 코드](../../analysis/M1_structure/analysis.py), [결과표](../../outputs/M1_structure/tables/) |
| 재현·전달 | [M1 대시보드 안내](../../analysis/M1_structure/dashboard/README.md), [통합 대시보드의 M1 화면](../../dashboard/pages/M1_structure.py), [그림](../../outputs/M1_structure/figures/) |

<!-- M1 자동생성 시작 -->
## 자동 갱신되는 M1 분석 근거

- 원본 CSV·표별 메타데이터 확인 표: 11개, 분석 기간: 2020~2024년
- 검증표의 추가 확인 항목: 13건
- 결과 표·그림·기초통계는 아래 자동 생성 기록에서 확인할 수 있습니다.
- [자동 생성 프로젝트 증거](./project_evidence.md)
- [보고서 작성 자료](../../outputs/M1_structure/reports/analysis_report_materials.md)
- [커밋 근거 로그](./activity_log.csv)
<!-- M1 자동생성 끝 -->

## 자동화는 이렇게 동작합니다

1. `preprocess.py`가 정제 자료를 만들고, `analysis.py`가 핵심 표·그림·보고자료를 만듭니다.
2. `analysis.py`가 끝날 때 [`update_member_portfolio.py`](../../scripts/update_member_portfolio.py)를 자동 실행합니다.
3. 이 스크립트가 아래 포트폴리오 기록을 현재 결과에 맞게 다시 씁니다.

자동 기록은 `work/member-01` 브랜치와 Git 작성자 이메일 설정이 필요합니다. 다른 브랜치이거나 이메일이 설정되지 않으면 기록 단계에서 오류가 납니다.

| 저장 파일 | 자동으로 하는 일 |
| --- | --- |
| [`activity_log.csv`](./activity_log.csv) | `work/member-01`에서 현재 Git 작성자 이메일과 일치하는 M1 커밋을 기록합니다. 커밋 전 변경은 포함되지 않습니다. |
| [`project_evidence.md`](./project_evidence.md) | 현재 표·그림 개수, 자료 기간, 기초 수치와 커밋 근거를 기록합니다. 실행할 때 최신 내용으로 바뀝니다. |
| 이 README | `M1 자동생성` 표시 사이의 내용만 갱신합니다. 나머지 소개와 회고는 유지됩니다. |

기록은 이 폴더에 있는 파일로 저장됩니다. 분석 실행만으로 GitHub에 전송되지는 않습니다. 커밋·Push를 해야 팀 저장소에 올라가며, 개인 저장소와는 아직 연결되어 있지 않습니다.

## 자료와 한계

- 실제 다운로드한 KOSIS 표 11개, 기간 2020~2024년. [원본·메타데이터](../../data/original/M1_structure/)와 [정제 자료](../../data/processed/M1_structure/)를 분리합니다.
- 외부 비교자료는 후보·확보 상태를 구분합니다. 분모·모집단·단위가 확인되지 않으면 경제 전체 기여율을 계산하지 않습니다.
- 수치·성과·개인 기여는 실제 기록으로 확인되는 내용만 사용합니다.

## 실행과 GitHub 저장

저장소 루트 PowerShell에서 전처리 후 분석을 실행합니다. 두 번째 명령이 포트폴리오 기록도 자동 갱신합니다.

```powershell
uv run --no-sync python analysis\M1_structure\preprocess.py
uv run --no-sync python analysis\M1_structure\analysis.py
```

분석 결과를 커밋한 뒤 그 커밋을 활동 로그에도 넣고 싶으면 갱신 명령을 한 번 더 실행합니다. GitHub 전송은 별도로 본인 브랜치에 Push해야 합니다.

```powershell
uv run --no-sync python scripts\update_member_portfolio.py
```

## 대시보드만 보기

분석 결과 파일이 이미 있다면 전처리·분석을 다시 실행하지 않고 M1 화면만 바로 열 수 있습니다. 주제별 화면 코드는 [M1 대시보드 폴더](../../analysis/M1_structure/dashboard/)에 있으며, 공용 `dashboard/` 코드는 수정하지 않습니다. 이 화면은 기존 `outputs/M1_structure/`의 CSV·그림을 읽어 보여줄 뿐, 분석이나 포트폴리오 기록을 실행하지 않습니다. 결과 파일이 아직 없다면 처음 한 번은 위의 전처리와 분석을 먼저 실행합니다.

```powershell
uv run --no-sync python -m streamlit run analysis\M1_structure\dashboard\app.py
```

이 명령은 팀 공용 앱과 별도로 M1 메뉴가 있는 대시보드를 엽니다. 앱 안의 메뉴 페이지는 같은 서버와 포트를 사용합니다.

현재 기록은 팀 저장소 안의 [`portfolio/member_01/`](./)에 쌓입니다. 개인 저장소를 만들더라도 이 자동화가 그곳으로 보내지는 것은 아닙니다. 현재 브랜치를 개인 저장소에 그대로 Push하면 포트폴리오 폴더뿐 아니라 프로젝트 전체가 올라갈 수 있으므로, 개인용 자료만 골라 별도로 옮겨야 합니다. 원본 데이터는 이용·재배포 조건을 확인하기 전에는 복사하거나 공개하지 않습니다.

개인 경험·배운 점·실제 판단은 [기여·회고 기록](./writing/contribution_notes.md) 또는 [템플릿](./writing/template.md)에 직접 적습니다.

## 소개 문장 초안

> 중견기업 통계를 산업·규모별로 비교하고, 경영기획에 활용할 수 있는 구조 변화와 자료의 해석 범위를 정리했습니다.

실제 본인 기여와 확인한 결과에 맞춰 수정합니다. 공개 전 원본의 이용조건, 수치 출처, 개인 기여와 팀 결과의 구분을 확인하세요.
