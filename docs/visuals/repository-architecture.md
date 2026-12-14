# Repository Architecture — 저장소 구조

## 전체 계층

```mermaid
flowchart TB
    U["6인 팀원 · VS Code"] --> G["GitHub · main / work/member-01~06"]
    G --> C["config/ · 공통 계약"]
    G --> D["data/ · 원본·메타데이터·매핑·승인 CSV"]
    G --> S["src/ · 공통 Python 모듈"]
    G --> R["scripts/ · 설치·실행·검수"]
    G --> T["tests/ · 회귀 검수"]
    S --> A["analysis/ · 6개 직무 + 통합"]
    D --> A
    A --> V["dashboard/ · 통합 1 + 직무 6"]
    A --> O["outputs/ · 표·그림·보고서"]
    V --> O
    O --> P["portfolio/ · 개인·팀 기여 증거"]
    G --> M["docs/ · 명세·운영·시각 가이드"]
    G --> AI["ai/ + .github/skills/ · 프롬프트·스킬"]
```

## 폴더별 책임

| 경로 | 책임 | 변경 주체 |
|---|---|---|
| config/ | 직무·경로·프로젝트·데이터 계약 | 공통 Issue 담당자 |
| data/original/ | 원본 CSV 보존, 로컬 전용 | 해당 데이터 담당자 |
| data/metadata/ | 137개 후보·권리·최신성·수집·승인 대장 | 데이터 담당자 + 리뷰어 |
| data/reference/ | 표별 YAML 매핑 | 해당 데이터 담당자 |
| data/processed/ | 승인된 표준 CSV | 승인 담당자 |
| src/ | 공통 데이터·승인·시각화·백업 모듈 | 별도 공통 Issue 담당자 |
| scripts/ | 환경 설치·실행·데이터 준비·검수 | 공통 Issue 담당자 |
| tests/ | 계약·회귀·UI 검수 | 변경 작성자 + 리뷰어 |
| analysis/ | 직무별·통합 Python 분석 | 직무 담당자 |
| dashboard/ | 통합 홈과 6개 직무 화면 | 직무 담당자 + 통합 담당자 |
| outputs/ | 검수된 표·그림·보고서 | 해당 분석 담당자 |
| portfolio/ | 직접 기여·팀 성과 증거 | 각 팀원 |
| docs/, ai/, .github/ | 운영 규칙·교육·자동화 | 문서/운영 담당자 |

## 데이터·코드 경계

- 원본 CSV는 수정하지 않고 data/original/에 보존합니다.
- 미승인 후보는 .work/candidates/에만 둡니다.
- 승인된 CSV만 data/processed/ 및 manifest를 통해 조회합니다.
- Python 실행환경은 Python 3.12 기본, 3.13 지원입니다.
- Jupyter/Notebook, SQL/PostgreSQL, 공통 Ollama/로컬 AI는 현행 공통 환경에서 제외합니다.

[전체 파일 색인](../repository-file-index.md) · [코드 읽기 가이드](../code-reading-guide.md)
