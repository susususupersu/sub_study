# KOSIS 137개 통계표 — 6개 직무 분류 후보

## 목적과 범위

기존 KOSIS 공개 웹 목록 137개 표 ID와 11개 하위 분류를 그대로 보존하면서, 확정된 6개 직무의 분석 범위에 맞춘 **분류 후보**를 별도 생성한다.

- 원본 목록: data/metadata/kosis_web_inventory_full.csv
- 기존 카탈로그: data/metadata/catalog.csv
- 신규 후보 파일: data/metadata/domain_assignment_candidates.csv
- 원문 메타데이터 검토 대장: data/metadata/kosis_domain_review_register.csv
- 재생성 코드: src/domain_assignment.py / scripts/build_domain_candidates.py
- 메타데이터 결합 코드: scripts/build_kosis_domain_review_register.py

후보 파일은 실제 통계 관측값이 아니다. 개별 표의 상세 정의·모집단·단위·주석·이용권리 최종 확인 및 팀 검토 전이므로 모든 행의 review_status는 candidate_requires_review다.

## 6개 직무별 후보 집계

| 내부 코드 | 확정 직무 | 후보 표 수 | 분류 기준 |
|---|---|---:|---|
| structure | 경영기획 | 18 | 기업 현황·규모·유형·기업구조·가업승계 |
| management | 경영관리 | 19 | 기업 운영·공급망 관계·ESG·경영환경 |
| employment | 인사 | 19 | 인력·채용·보상·이직 |
| innovation | 전략기획 | 41 | 기술혁신·R&D·신사업·투자 |
| market | 마케팅 | 27 | 수출·국제화·해외시장 진출 |
| finance | 재무·회계·총무 | 13 | 재무성과·자금조달·금융·결제조건 |
| **합계** | **6개 직무** | **137** | 원본 ID 137개 전부 1회씩 연결 |

이 숫자는 공개 목록의 분류·표 제목에 근거한 작업 배분 후보이며, 업무량·분석 난이도·자료 가용성을 보장하는 수치가 아니다. 담당자별 실제 계정은 미배정 상태다.

## 하위 분류별 분류 규칙

| 원본 하위 분류 | 원본 표 수 | 6개 직무 후보 | 규칙 |
|---|---:|---|---|
| 중견기업 기본현황 | 11 | 경영기획 10 / 재무·회계 1 | 기업 수·산업·규모·업력은 structure. 매출액·영업이익·자산·부채 종합표는 finance |
| 인재확보 | 19 | 인사 19 | 인력현황·채용·학력·직무·보상·이직 |
| 기술혁신 | 22 | 전략기획 22 | 기술개발·R&D·지식재산·산학협력 |
| 신사업 추진 | 12 | 전략기획 12 | 신사업 발굴·추진·신사업 매출·신사업 투자 |
| 투자현황 | 7 | 전략기획 7 | 사용자 확정 직무 04의 '투자·혁신(기획)' 범위에 맞춰 innovation 후보로 배정 |
| 금융 및 자금조달 | 10 | 재무·회계 10 | 자금조달·금리·금융·정책자금 |
| 국제화 추진 | 27 | 마케팅 27 | 수출·해외시장·현지법인·FTA |
| 수·위탁 거래 및 동반 성장 | 9 | 경영관리 7 / 재무·회계 2 | 거래관계·불공정 거래·납품단가·동반성장은 management. 결제기간·결제수단 표는 finance |
| 기업의 사회적 책임 | 5 | 경영관리 5 | 사회적 책임 경영 및 사회공헌 |
| 중견기업 진입 및 성장 | 3 | 경영기획 3 | M&A 경험·형태·활성화 정책은 기업구조·성장 구조 관점 |
| 기타 | 12 | 경영기획 5 / 경영관리 7 | 가업승계 3 및 중소기업 회귀 검토 2는 structure. ESG 4, 지원정책 2, 경영 애로사항 1은 management |

## 경계가 있는 분류의 판단 근거

1. **투자현황 7개 → innovation**: 재무제표상 자금 흐름을 분석하는 목적보다 투자실적·투자계획·R&D 및 설비 투자전략을 분석하는 직무 04의 업무 범위에 맞춘다. 재무성과·부채·자금조달 표와 구분한다.
2. **수·위탁 거래 7개 → management**: 거래 단계·거래관계·불공정 거래·납품단가·동반성장은 기업 운영 및 공급망 관계를 다룬다.
3. **수·위탁 결제조건 2개 → finance**: 결제기간과 결제수단은 자금 회수·지급 및 운전자금 관리와 직접 연결된다.
4. **기업의 사회적 책임 5개 → management**: ESG·사회공헌을 기업 운영·경영관리 활동으로 분류한다.
5. **기타 12개**: 가업승계와 중소기업 회귀 검토는 기업의 소유·규모·지위 구조에, ESG·지원정책·경영 애로사항은 경영환경·관리 활동에 배정한다.

경계가 있는 규칙은 confidence=medium_low로 표시했다(중견기업 기본현황의 재무성과 1, 투자현황 7, 수·위탁 거래 9, 기업의 사회적 책임 5, 기타 12개 = 34개). 나머지 103개는 medium이다. 이는 통계표의 공식 적합성 판정이 아니라 6개 직무별 검토 후보의 신뢰도 표시다.

## 원본 보존 및 승인 경계

- 원본 kosis_web_inventory_full.csv를 수정하지 않는다.
- catalog.csv의 기존 137개 행·ID·원문 URL·표명은 그대로 둔다.
- catalog.domain 및 catalog.owner는 이 후보 생성 단계에서 채우지 않는다.
- 모든 카탈로그 행의 status는 listed_metadata_pending, usage_rights는 individual_rights_pending 상태로 유지한다.
- proposed_member_slot은 member_01~member_06 작업공간 연결 후보일 뿐, 실제 사람·GitHub 계정·업무 담당 확정이 아니다.
- 후보 분류 승인 후 별도 검토자가 catalog.domain에 확정 영역을 반영할 수 있다. 원문 정의·모집단·조사방법·단위·분류·주석·이용권리 검수는 별도 완료해야 한다.
- 실제 KOSIS 관측값 CSV 수집·적재·분석은 팀원이 수행한다. 이 작업은 실제 통계값을 만들거나 다운로드하지 않는다.

## 재생성 및 검수

저장소 루트에서:

    python scripts/build_domain_candidates.py --overwrite
    python -m pytest -q tests/test_domain_assignment.py

생성기는 다음을 검사한다.

- inventory와 catalog의 137개 dataset_id 집합 및 org_id/table_id/table_name/source_url 일치
- canonical dataset_id 및 KOSIS 공식 URL의 orgId/tableId 정합성
- 11개 하위 분류별 기존 표 수 보존
- 중복·누락 ID 및 미분류 카테고리/표명 거부
- 6개 도메인과 team.json의 직무·작업 슬롯 연결
- 출력 137행, 각 행의 candidate_requires_review 상태
- 원본 inventory와 catalog는 읽기 전용으로 취급하고 변경하지 않음

## 미완료 사항

- 137개 개별 표의 공식 상세 정의·모집단·단위·분류 개정·주석·이용권리 최종 승인
- 경계 분류의 팀원 합의 및 검토자 기록
- 실제 GitHub 계정별 담당자 배정
- 원문과 수록기간·시계열 단절의 최신성 재확인

이 항목들이 끝나기 전에는 후보를 승인된 카탈로그나 실제 데이터 분석 입력으로 사용하지 않는다.


## 상세 메타데이터 결합 대장

137개 분류 후보를 11개 및 126개 KOSIS 상세 메타데이터 증거와 table_id로 결합한 검토 대장은 [kosis-domain-review-register.md](kosis-domain-review-register.md)를 따른다. 대장은 표명·원문 URL 일치를 검사하고 단위·모집단·이용권리·직무 분류의 검토 칸을 pending으로 둔다. 검토 완료 전 catalog 승인 상태를 변경하지 않는다.
