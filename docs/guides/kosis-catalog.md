# KOSIS 통계표 전수 목록 확보 절차
상태: 실제 대상 분류 ID 및 전체 표 수 미확인. KOSIS 키 미등록. 후보 목록을 공식 목록으로 간주하지 않는다.
1. https://kosis.kr/ 에서 국내통계 주제별 > 기업경영 > 중견기업기본통계 > 중견기업(2015년 이후) 경로로 이동. 중견기업 후보기업은 제외.
2. https://kosis.kr/openapi/devGuide/devGuide_0101List.do 의 통계목록 URL 생성으로 대상 시작목록 ID(parentListId)를 확인한다. 화면 경로와 ID가 일치하는지 다른 팀원이 확인한다.
3. 개인 API 키를 .env에 로컬 등록(발급/계정은 별도 승인). 코드, URL, 화면 캡처, 로그에 키를 남기지 않는다.
4. 저장소 루트에서 python scripts/collect_catalog.py --root-id <확인한_ID> --confirm-scope 실행. data/interim/catalog_candidate.csv 신규 생성; 기존 후보를 덮어쓰지 않음.
5. 웹의 하위 전체 목록과 ID·개수를 대조. 누락, 중복, API 미제공 표 별도 기록. 후보에는 공식 수록기간/모집단/단위 등이 아직 비어 있으므로 검수 후 data/metadata/catalog.csv에 반영.
6. 분야별 분류는 표명뿐 아니라 조사 대상·분류·측정 항목·업무량을 기준으로 결정. 매출, 기업 수, 종사자 등은 일반현황과 실태조사를 구별. 5인 업무량 균형과 통합 가능성을 우선.
7. 통계자료 API는 공식 URL 생성 도구에서 분류·항목·수록주기를 확인한 뒤 대표 통계표 1개를 수동 결과와 대조. API 오류/자료 제한/누락은 실패 기록.
8. 산업통상부 2024년 중견기업 기본통계 발표(https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/171400/view)는 일반현황과 실태조사 분석 방향 참고용. 이 자료만으로 KOSIS 전체 목록을 확정하지 않는다.
공식 API 출처: https://kosis.kr/openapi/devGuide/devGuide_0101List.do 및 https://kosis.kr/openapi/devGuide/devGuide_0203List.do .

## 대상 분류 ID 탐색 보완
개인 KOSIS API 키 설정 후 `python scripts/discover_kosis_scope.py` 실행. 공식 주제별 루트 A부터 기업경영 → 중견기업기본통계 → 중견기업(2015년 이후) 정확한 경로를 탐색한다. 이름은 공백만 정규화하며, 누락/복수 일치 시 중단. 출력한 경로와 ID를 KOSIS 웹에서 대조한 뒤 collect_catalog.py 실행. 실제 인증 조회는 아직 미실시.
## 통계 작성 기준 확인
산업통상자원부 2025-01-06 발표(2023년 결산 기준)는 기업수·매출·종사자 등 일반현황과 중견기업 1,800개 대상 투자·기술개발 등 실태조사를 구분한다. 일반현황과 표본 실태조사를 동일 관측 집단으로 취급하지 않는다. 이는 조사 정의 검수 참고용이며 KOSIS 전체 표 개수나 실제 표 ID를 대체하지 않는다.
출처: https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/170007/view

## 2026-12-08 실제 화면 확인
실제 UI 경로는 기업경영 > 중견기업 기본통계 > 중견기업 > 2015년 이후의 네 단계로 확인되어 API 탐색 기본 경로를 수정했다. API 분류 구조 일치 여부는 인증 조회 후 검증. [실제 화면 1차 목록](kosis-web-inventory.md) 81개 확보; 전체 전수 목록 미확정. 접힌 5개 분류와 공식 표 ID 추가 확인 필요.
