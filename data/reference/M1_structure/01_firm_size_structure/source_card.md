# ① 기업규모 구도 — 외부자료 출처 카드 (`01_firm_size_structure`)

- **작성일**: 2026-12-23
- **목적**: 전체 기업(대·중견·중소) 구도 속 중견기업의 상대적 위치 파악(Q7)
- **주의**: 본 폴더는 CSV 원문 자동 다운로드가 아닌 메타·제약사항 기록 카드입니다. KOSIS CSV는 브라우저/API 키를 통해 수동 확보 후 적재하세요.

## 후보 통계표 목록

2026-12-25 재검증. [중기부 2024년 기준 공표](https://www.mss.go.kr/site/smba/ex/bbs/View.do?bcIdx=1070853&cbIdx=86)에서 중소기업 8,499,552개와 종사자 19,124,806명을 확인했다. [중소기업중앙회 전체 기업 표](https://www.kbiz.or.kr/ko/contents/contents/contents.do?mnSeq=321)에서 같은 통계의 전체 기업 8,511,712개와 종사자 23,779,805명을 확인했다. [중기부 전산업 통계 안내](https://mss.go.kr/site/smba/contents/view.do?menuCd=20304030100002024122852&siteCd=smba)의 기업규모는 전체·중소기업·중소기업 외로 구성된다. 중소기업 외 수치를 법정 대기업 수치로 해석하거나 외부 전체에서 중견기업을 빼서 같은 모집단의 대기업을 역산하지 않는다. 산업부 2024년 공표치는 출처별 전국 집계로 나란히 제시한다. 아래 표 ID별 최신 수록 기간과 분류는 별도 확인 대상이다.

| 표 ID | 통계명 / 제공기관 | 공식 URL | 수록기간 | 산업분류 | 관측단위 | 이용조건 | 분류 상태 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `DT_BR_A002` | 산업대분류별·조직형태별·기업규모별 기업수 (중소벤처기업부, `orgId=142`) | [KOSIS](https://kosis.kr/statHtml/statHtml.do?sso=ok&returnurl=https%3A%2F%2Fkosis.kr%3A443%2FstatHtml%2FstatHtml.do%3Fmode%3D%26conn_path%3D%26list_id%3D%26dbUser%3DNSI.%26tblId%3DDT_BR_A002%26vw_cd%3DMT_ZTIT%26itm_id%3D%26language%3Dko%26pub%3D%26orgId%3D142%26) | 2019~2023년 (2024년 수록 여부 미확인) | KSIC 10차·11차 병행 | 기업체(원문 메타 확인 필요) | 공공누리 제1유형(출처표시) 원칙, 개별 표 조건 미확인 | **조건부 비교 가능** (KSIC 10차·2020~2023 한정) |
| `DT_BR11_C002` | 산업대분류별·조직형태별·기업규모별 매출액 (중소벤처기업부, `orgId=142`) | [KOSIS](https://kosis.kr/statHtml/statHtml.do?orgId=142&tblId=DT_BR11_C002) | 미확인 | **KSIC 11차** | 기업체(원문 메타 확인 필요) | 공공누리 제1유형(출처표시) 원칙, 개별 표 조건 미확인 | **직접 결합 금지** (내부 KSIC 10차와 차수 불일치) |
| `DT_1BD1022` | 산업별 기업규모별 기업수 (통계청 기업생멸행정통계, `orgId=101`) | [KOSIS](https://kosis.kr/statHtml/statHtml.do?sso=ok&returnurl=https%3A%2F%2Fkosis.kr%3A443%2FstatHtml%2FstatHtml.do%3Fconn_%3D%26tblId%3DDT_1BD1022%26language%3Dkor%26orgId%3D101%26) | 2016~2023년 (갱신 2024-12-27, 2024년 미수록) | 미확인 | 미확인 | 공공누리 제1유형(출처표시) 원칙, 개별 표 조건 미확인 | **미확인·보류** |

## 미다운로드 사유 및 수동 확보 절차
- **미다운로드 사유**: KOSIS 통계표 CSV는 웹 UI 선택 조건(시점·분류·항목) 또는 OpenAPI 인증키가 필요하며, 비대화형 일괄 다운로드 불가.
- **수동 확보 절차**:
  1. 위 KOSIS URL 접속 후 `조회설정`에서 **산업분류 차수(KSIC 10차)** 및 **수록기간(2020~2023년)** 확인.
  2. 상단 `통계표 설명/주석`에서 모집단·중견기업 정의·이용조건(공공누리 유형) 캡처 또는 텍스트 저장.
  3. CSV(`utf-8-sig`) 내려받기 후 본 폴더에 `<표ID>_<기준연도>.csv` 및 `<표ID>_meta.txt`로 저장.
