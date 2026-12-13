# 직무별 분석 및 통합 계약 (실제 데이터 조사 후 확정)
- 화면·문서에는 `config/team.json`의 회사 직무명(`job_function`)을 표시한다. 개인 고정 브랜치는 호환성을 위해 `branch_prefix` 필드에 정확한 `work/member-XX` 이름을 저장하며 하위 브랜치 이름공간으로 사용하지 않는다. `proposed_area`의 내부 코드는 `structure`, `management`, `employment`, `innovation`, `market`, `finance`로 고정하며, 폴더·CSV·Issue 라벨 호환을 위해 유지한다.
- 직무별 Python 스크립트, CSV, `src` 모듈, `outputs/01_structure`~`outputs/06_finance` 아래 `tables/`, `figures/`, `reports/`, Dashboard 페이지, portfolio를 독립 관리한다.
- 각 질문마다 데이터 표 ID, canonical dataset_id, 모집단, 측정 단위, 집계 수준, 분류 버전, 수록기간, 결측 사유, 기준 연도 및 제외 사유를 명시한다.
- 표준 관측 스키마 KEY: KOSIS `table_id` / year / population_code / classification_version / grain / dimension_key / metric_code / unit. `value`와 `missing_reason`은 별도. 관리대장 `dataset_id`는 `org_id:table_id`이며 관측값의 `table_id`와 구분한다.
- 직무별 파생 지표: 지표명, 계산식, 분모, 기준연도, 출처 표 ID, 대상 모집단 및 단위 기록. 비율/평균 단순 합산 금지.
- 세로 결합과 통계적 비교용 병합은 다르다. 병합은 `merge_registry.csv`에 좌·우 dataset_id, 세미콜론 구분 키, 모집단·집계 수준·분류·단위·분모 검토, 허용 cardinality, 승인 상태, 검수자, 사유를 기록한 뒤 실행한다. `many_to_many`는 자동 병합 대상에서 제외한다.
- 결과 제출: CSV + 재현 가능한 Python `.py` 분석 스크립트 + 검수된 표/그래프 + 해석/한계 + PR. 다른 팀원은 clean checkout에서 실행하고 원자료/결과를 대조.
- 자료 확보 전 실제 분석 질문, 공통 키, 필터를 확정하지 않는다.
