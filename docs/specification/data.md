# 데이터 표준
공식 출처: https://kosis.kr/ 및 https://kosis.kr/openapi/ . 정확한 통계표 링크와 이용조건은 catalog에 기록.
1. 전체 하위 목록을 표 ID 기준 수집. 담당자·실제 수록기간·모집단·조사 방식·주석·단위·분류 개정·수집조건 기록. 조회 실패/중복/미활용 사유도 기록. 현재 목록 미확보.
2. 원본은 수정 금지. 수집시 SHA256과 다운로드 시점 기록. 재배포 권한 확인 전 공개 금지. 기존 원본을 덮어쓰지 않고 버전 구분.
3. 표별 원본 구조를 보존하면서 정규화: year, population_code, classification_version, grain, dimension_key, metric_code, unit, value, missing_reason, table_id. dimension_key는 표별 분류 조합을 일관된 규칙으로 기록. 원본의 차원과 코드를 손실하지 않는다. 집계/세부 수준 별도.
4. 0과 결측/비공개/해당없음 구분. 비율은 분모/가중치 확인, 총계와 세부 항목 중복 합산 금지. 일반현황과 표본 실태조사 혼합 금지. 집계 자료를 개별 기업 표본으로 해석 금지.
5. merge_registry에서 두 표의 모집단·조사 방식·연도·분류 버전·집계수준·단위·분모 검토. 결측 키/중복 검사, outer merge로 누락 확인, validate로 cardinality 명시. 호환되지 않으면 별도 테이블로 유지. 다대다 기본 금지.
6. 분야별 결과는 outputs/tables/<domain>/에 CSV, figures/<domain>/에 PNG; 분석 질문/단위/출처/해석/한계를 노트북에 기록. 통합은 검수된 테이블을 읽는다.
7. 실제 통계표 조사 후 data schema 및 분야별 키 계약을 PR로 확정. 초기 합성 fixture를 실제 수치로 발표하지 않는다.

## 실제 분석 승인 및 적재 게이트
- canonical dataset ID는 `org_id:table_id`이며 표준 관측값의 `table_id` 필드에도 canonical ID를 저장한다.
- `status=approved_for_analysis` 외에도 `usage_rights`가 `analysis_allowed` 또는 `redistribution_allowed`여야 한다. 이는 프로젝트 내부 상태 코드이며 KOSIS의 공식 라이선스 분류가 아니다.
- 표명, KOSIS 공식 URL의 orgId/tblId, 모집단, 조사 방식, 수록기간, 차원 정의, 단위가 모두 검수되어야 한다.
- 후보 CSV의 output SHA256뿐 아니라 원본 파일과 매핑 파일의 SHA256 및 프로젝트 상대 경로를 검증한다. 원본·매핑·후보는 기존 파일을 덮어쓰지 않고 버전별로 보존한다.
- 적재 CLI의 확인 플래그는 사람의 확인 의사표시일 뿐 catalog 검수를 대체하지 않는다. 실제 catalog 승인과 이용조건 검수 전에는 로컬 DB 적재도 차단한다.
