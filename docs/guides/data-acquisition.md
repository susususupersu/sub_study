# KOSIS 데이터 착수 및 승인
137개 후보의 상세정보 증거는 data/metadata에 보존되어 있다. 모든 후보는 분석 승인 전이다.
1. catalog의 표 ID와 공식 출처, 기간, 모집단, 조사 방법, 분류, 지표, 단위, 권리 확인.
2. 담당 직무 및 분석 질문 합의. 공식 KOSIS CSV 다운로드 및 원본 SHA 기록. 미확인 권리 자료는 공개 Git 제외.
3. 데이터 사전과 매핑을 작성한 후 [전처리](data-processing.md) 실행. 후보 CSV/JSON 검수 및 승인.
4. 승인된 공개 가능 데이터만 processed와 manifest에 연결한다. dataset_id, source_url, path, sha256 필수. 동일 ID의 활성 manifest는 하나만 허용.
5. 직무별 Python 스크립트과 Dashboard에서 승인 데이터만 조회한다. 테스트 합성값은 자동화 테스트 안에서만 생성하며 사용자 화면에는 표시하지 않는다.
API는 .env의 KOSIS_API_KEY를 로컬에서만 사용하고 실제 인증 및 호출은 별도 검수한다.
