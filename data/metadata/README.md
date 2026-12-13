# 메타데이터 관리

모든 CSV는 UTF-8 BOM을 기본 인코딩으로 저장합니다. 원본 파일은 변경하지 않고, 파생 후보는 별도 파일로 관리합니다.

| 파일 | 역할 | 현재 의미 |
|---|---|---|
| catalog.csv | 정식 통계표 카탈로그 | 137개 목록, 전부 listed_metadata_pending |
| kosis_web_inventory_full.csv | KOSIS 웹 목록 원본 증거 | 137개 표 ID 및 표시 수록기간 |
| domain_assignment_candidates.csv | 6개 직무 분류 후보 | 137행, 팀 승인 전 |
| kosis_domain_review_register.csv | 상세 메타데이터 검토 대장 | 137행, 정의·단위·모집단·권리 검토 대기 |
| kosis_acquisition_register.csv | 데이터 수집·셋업 진행 대장 | 137행, 원본 CSV·매핑·후보·검토 상태 추적 |
| dictionary.csv | 표준 필드 사전 | 실제 원문 확인 후 작성 |
| manifest.csv | 승인 파일 경로·해시 목록 | 승인 데이터 등록 전 |
| merge_registry.csv | 통합 병합 승인 대장 | 모집단·단위·분모·카디널리티 확인 전 |

주의:
- proposed_area 및 proposed_member_slot은 작업공간을 위한 잠정 분류이며 최종 담당 배정이 아닙니다.
- 표시 수록기간과 메타데이터 관찰일은 관측값의 실제 기간·현재 유효성을 보증하지 않습니다.
- 권리·단위·모집단·분류가 확인되기 전에는 catalog 승인 상태를 변경하지 않습니다.
- 실제 통계값, API 키, 원본 다운로드 파일은 공개 저장소에 저장하지 않습니다.
