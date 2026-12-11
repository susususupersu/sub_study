# sub_study 문서 허브

저장소를 처음 접하는 팀원과 기존 개발자가 **무엇을 어디서 찾고, 어떤 순서로 사용하며, 무엇을 수정하면 안 되는지** 빠르게 확인하는 개발·분석·결과물 참고 공간입니다.

> 기준 저장소: `susususupersu/sub_study` · 기준 브랜치: `main` · 문서 기준 커밋: `64fa3b85b3f1af8c7c4ccb420b35932fcb570f19` · 조사일: 2026-12-09

## 먼저 읽을 문서

| 목적 | 문서 | 설명 |
|---|---|---|
| 전체 구조 파악 | [01. Repository Map](repository-map.md) | 192개 파일, 82개 디렉터리의 계층·역할·수정 위치 |
| 데이터 이해 | [02. Data Architecture](data-architecture.md) | KOSIS 목록→원본→메타데이터→전처리→DB→분석 흐름 |
| 개발·실행 | [03. Development Guide](development-guide.md) | 환경, Python, SQL, Notebook, Streamlit, Scripts, Tests |
| 분석 수행 | [04. Analysis Guide](analysis-guide.md) | 5개 분야 및 종합 분석의 입력·절차·제출 기준 |
| 결과물 확인 | [05. Output Guide](output-guide.md) | 표·그래프·보고서·대시보드·포트폴리오의 경로와 규칙 |
| 협업 절차 | [06. Workflow Guide](workflow-guide.md) | Issue→Branch→개발→테스트→PR→Review→Merge→Release |
| 코드 읽기 | [07. Code Reading Guide](code-reading-guide.md) | 한국어 주석·Docstring·함수·변수·실행 흐름 이해 |
| 코드 예제 | [08. Code Examples](code-examples.md) | 실제 fixture 기반 함수 호출·입력·출력·오류 사례 |

## 저장소 최상위 문서와 역할

- [README.md](../README.md): 프로젝트 소개와 첫 참여자 시작 안내. 짧은 진입 페이지로 유지합니다.
- [CONTRIBUTING.md](../CONTRIBUTING.md): Git 협업·리뷰·병합 규칙.
- [AGENTS.md](../AGENTS.md): AI 개발 작업 시 먼저 지켜야 할 공통 규칙.
- [docs/start-here.md](start-here.md): 현재 업무와 첫날 작업 순서.
- [docs/specification/project.md](specification/project.md): 프로젝트 범위·합의·별도 승인 항목.
- [docs/specification/data.md](specification/data.md): 데이터 보존·표준화·병합 원칙.
- [docs/qa.md](qa.md): 실제 검수 통과/미완료 현황. 완료 상태는 이 파일과 CI 증거를 함께 확인합니다.

## 권장 읽기 순서

1. README에서 프로젝트 목표와 현재 상태 확인
2. 이 문서 허브에서 Repository Map으로 저장소 위치 파악
3. Data Architecture에서 데이터 흐름 및 승인 게이트 이해
4. Development Guide에서 본인 PC 실행환경 확인
5. Analysis Guide에서 담당 분야와 종합 분석 방식 확인
6. Output Guide에서 결과물 저장 및 제출 위치 확인
7. Workflow Guide와 CONTRIBUTING에서 협업·리뷰 절차 확인

## 상태와 해석의 원칙

- **현재 구현**: 기준 커밋에서 파일과 코드를 확인한 사실.
- **계획/잠정**: 명세에는 있지만 실제 운영·팀 합의·데이터 검수가 끝나지 않은 항목.
- **미구현/미검증**: 파일이 없거나 실제 실행 증거가 확인되지 않은 항목.
- 합성 fixture는 코드와 UI 테스트를 위한 가상 데이터이며 공식 중견기업 통계가 아닙니다.
- KOSIS 통계표 목록이 확보되었다는 사실만으로 단위·모집단·분류·이용조건·수치가 승인된 것은 아닙니다.
- GitHub Actions 성공은 해당 workflow에서 실행한 테스트 통과를 의미하며, 5인 PC·공동 DB·실제 통계 분석의 성공을 대신하지 않습니다.
- 데이터 이용조건은 코드 라이선스와 별개입니다. 개별 통계표 이용조건 확인 전 원본을 공개 저장소에 추가하지 않습니다.

## 기준 범위

기준 커밋의 Git tree는 파일 192개, 디렉터리 82개(총 tree 항목 274개)입니다. 새 파일 추가·삭제·이동이 병합되면 Repository Map의 경로와 파일 수를 다시 대조해야 합니다. PR 브랜치의 문서는 main 병합 전까지 참고용 제안이며, 저장소의 공식 운영 규칙을 자동 변경하지 않습니다.

## 기존 13페이지 Repository 구조 안내서와의 대응

2026-12-08 제작본 「sub_study Repository 구조 안내서」(13페이지, 당시 파일 192개)를 기준으로 구성과 설명 깊이를 이어받았습니다. 당시 PDF 원본 바이너리는 이번 작업 세션의 파일 검색에서 다시 열리지 않았으므로, 이전 작업 기록에 남은 13개 장의 목차를 기준으로 내용 대응을 확인했습니다.

| 기존 PDF의 13개 장 | 이번 문서에서 이어받은 위치 |
|---|---|
| 1. 데이터 흐름·분야 배분 | [Data Architecture](data-architecture.md), [Analysis Guide](analysis-guide.md) |
| 2. 데이터 저장·설정 | [Repository Map](repository-map.md), [Data Architecture](data-architecture.md) |
| 3. PostgreSQL·SQL | [Development Guide](development-guide.md), [Data Architecture](data-architecture.md) |
| 4. Python | [Development Guide](development-guide.md) |
| 5. Notebook·Dashboard | [Development Guide](development-guide.md), [Analysis Guide](analysis-guide.md) |
| 6. Scripts | [Repository Map](repository-map.md), [Development Guide](development-guide.md) |
| 7. Tests | [Development Guide](development-guide.md), [Workflow Guide](workflow-guide.md) |
| 8. 명세·가이드 | 이 문서 허브 및 기존 `docs/specification/`, `docs/guides/` |
| 9. 변경·문서 템플릿 | [Workflow Guide](workflow-guide.md), 기존 `docs/templates/` |
| 10. GitHub·개발환경 | [Development Guide](development-guide.md), [Workflow Guide](workflow-guide.md) |
| 11. 16개 AI 스킬 | [Repository Map](repository-map.md), 기존 [AI 스킬 색인](../ai/skill-index.md) |
| 12. Outputs·Portfolio·루트 파일 | [Repository Map](repository-map.md), [Output Guide](output-guide.md) |
| 13. 팀 업무 순서 | [Workflow Guide](workflow-guide.md) |

이번 문서 허브는 PDF 목차를 단순 복사한 것이 아니라, 실제 현재 저장소 파일·코드·테스트에 맞춰 파일 경로와 현재 구현/미완료 범위를 함께 설명합니다. 이후 파일 변경은 Git PR로 문서와 코드를 함께 갱신하는 것을 원칙으로 합니다.
