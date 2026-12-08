# 분야별 분석 및 통합 계약 (실제 데이터 조사 후 확정)
- 분야별 notebook, SQL, src 모듈, outputs/tables/<domain>/, dashboard/pages, portfolio를 독립 관리.
- 각 질문마다 데이터 표 ID, 모집단, 측정 단위, 집계 수준, 분류 버전, 수록기간, 결측 사유, 기준 연도 및 제외 사유를 명시.
- 공통 표준 관측 스키마 KEY: table_id/year/population_code/classification_version/grain/dimension_key/metric_code/unit. value/missing_reason 별도. dimension_key는 원본 분류 조합을 충돌 없는 방식으로 인코딩(복합 차원은 명세 확정 후).
- 분야별 파생 지표: 지표명, 계산식, 분모, 기준연도, 출처 표 ID, 대상 모집단 및 단위 기록. 비율/평균 단순 합산 금지.
- 세로 결합과 통계적 비교용 병합은 다르다. 공통 키의 의미와 cardinality를 사람 검수 후 merge_registry에 기록하고, 불일치 자료는 별도 분석.
- 결과 제출: SQL + 재현 코드 + 노트북 + 검수된 표/그래프 + 해석/한계 + PR. 다른 팀원은 clean checkout에서 실행하고 원자료/결과를 대조.
- 5개 분야명은 잠정. 자료 확보 전 실제 분석 질문, 공통 키, 필터를 확정하지 않는다.
