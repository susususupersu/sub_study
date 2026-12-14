# Streamlit Dashboard 운영 가이드

> 실행 화면은 데이터 준비·승인 상태를 보여주는 도구입니다. 승인된 실제 자료가 없을 때 KPI가 비어 있는 것은 오류가 아닙니다.

## 1. 화면 구성

| 화면 | 실제 경로 | 목적 |
|---|---|---|
| 통합 홈 | `dashboard/app.py` | 137개 후보, 직무 배정, 원본·매핑·승인 및 병합 준비 상태 |
| 경영기획 | `dashboard/pages/1_structure.py` | 기업구조 분석 |
| 경영관리 | `dashboard/pages/2_management.py` | 경영 분석 |
| 인사 | `dashboard/pages/3_employment.py` | 고용·인재 분석 |
| 전략기획 | `dashboard/pages/4_innovation.py` | 투자·혁신 분석 |
| 마케팅 | `dashboard/pages/5_market.py` | 시장·성장 분석 |
| 재무·회계·총무 | `dashboard/pages/6_finance.py` | 재무·회계 분석 |

## 2. 실행

Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py
```

Linux/macOS:

```bash
.venv/bin/python -m streamlit run dashboard/app.py
```

브라우저에서 Streamlit이 출력한 로컬 주소를 엽니다. 종료는 실행한 터미널에서 `Ctrl+C`입니다. 저장소 실행 스크립트를 사용하려면 Windows `scripts/run_dashboard.bat`, Linux/macOS `bash scripts/run_dashboard.sh`를 이용합니다.

## 3. 통합 홈에서 확인할 항목

1. 전체 통계표 목록과 직무 배정 수
2. 검증된 분석 승인 통계표 수
3. 병합 승인 조합 수
4. 원본 CSV 수령·매핑 YAML·후보 쌍 생성 상태
5. 최신성 검수 상태
6. 통계표명·ID 검색, 상태 필터 및 공식 원문 링크
7. 병합 검수 대장과 각 직무 화면 이동

## 4. 현재 데이터 상태 (2026-12-14)

- `catalog.csv`에는 통계표 후보 137개가 등록되어 있습니다.
- 현재 catalog의 `domain`·`owner`는 비어 있어 승인된 분석영역 배정은 0/137입니다.
- 수집 대장의 원본 수령, 매핑, 후보 생성, 최신성·단위·모집단·권리 검수 및 최종 결정은 대기 상태입니다.
- 실제 관측값을 임의로 생성하지 않습니다. 실제 KPI가 표시되지 않는 것은 현재 상태와 일치합니다.

## 5. 데이터 접근 규칙

```mermaid
flowchart LR
    A["catalog 후보"] --> B["원본·권리·정의 검수"]
    B --> C["CSV + YAML 매핑"]
    C --> D["비공개 후보 + SHA256"]
    D --> E{"사람 승인"}
    E -->|대기/반려| F["조회 차단"]
    E -->|승인| G["manifest + processed CSV"]
    G --> H["Dashboard 조회"]
```

- 승인된 `catalog`, `manifest`, 권리·해시·스키마 검수 조건을 모두 통과한 자료만 조회합니다.
- 미승인·비공개 후보를 Dashboard에서 직접 읽지 않습니다.
- 합성 데이터는 자동화 테스트 내부에서만 사용하며 사용자 화면에 실제 통계처럼 표시하지 않습니다.
- 오류가 발생하면 승인 KPI와 조회를 중단하고 검수 로그를 확인합니다. 경고를 숨기거나 승인 조건을 낮추지 않습니다.

## 6. 화면 오류 대응

| 현상 | 먼저 확인할 것 | 조치 |
|---|---|---|
| 페이지 시작 실패 | .venv, pip check, 환경 검사 | setup 및 환경 검수 로그 확인 |
| 카탈로그 로드 실패 | CSV 인코딩·헤더·경로 | 원본을 보존하고 원인 기록 후 담당자 검토 |
| 승인 데이터 0개 | manifest 및 승인 대장 | 현재 미승인 상태인지 확인; 임의 데이터 생성 금지 |
| 직무 배정 0개 | catalog의 domain/owner | 분류 후보를 사람 검토 후 승인 반영 |
| 병합 차단 | merge_registry의 키·단위·모집단·cardinality | 병합하지 않고 정의를 재검토 |

[시각적 Dashboard 구조](../visuals/dashboard-map.md) · [데이터 처리 및 승인 흐름](data-processing.md) · [6인 직무·책임표](six-member-operation.md)
