# sub_study 저장소 구조 지도

기준: 2026-12-16 / PR #56 작업 브랜치 work/member-01. main 병합 전 상태와 구분해서 읽습니다.

## 1. 핵심 구조

\`\`\`text
sub_study/
├── README.md                    # 프로젝트 첫 화면
├── AGENTS.md                    # 기존 공통 규칙(원문 보존)
├── CONTRIBUTING.md              # 팀 협업 규칙
├── .python-version              # Python 버전 기준(현재 작업 브랜치 3.13.8)
├── requirements.txt             # 실행에 필요한 라이브러리
├── requirements.in              # 의존성 이름 목록
├── config/                      # 6인 직무·프로젝트 설정
├── scripts/                     # 설치·데이터 폴더·CSV 변환·실행 도구
├── data/
│   ├── original/                # KOSIS 원본 CSV, 로컬 보존
│   ├── metadata/                # 실제 수집한 표만 기록
│   ├── reference/               # 표 정의·선택적 매핑
│   └── processed/               # 변환·정제 CSV
├── src/                         # 공통 Python 함수
├── analysis/
│   ├── 00_environment.py        # 환경 확인
│   ├── 00_data_setup.py         # 데이터 현황
│   ├── 01_structure/            # M1 기업구조
│   ├── 02_management/           # M2 경영
│   ├── 03_employment/           # M3 고용·인재
│   ├── 04_innovation/           # M4 투자·혁신
│   ├── 05_market/               # M5 시장·성장
│   ├── 06_finance/              # M6 재무·회계
│   ├── 99_integration/          # 직무 결과 통합 확인
│   └── members/                 # 개인 연습·실험 공간
├── dashboard/                   # Streamlit 통합·직무별 화면
├── outputs/                     # 표·그래프·보고서
├── portfolio/                   # 개인별·팀 성과 기록
├── ai/                          # 선택형 프롬프트·AI 참고자료
├── docs/                        # 사용설명서·시각자료·결정 기록
└── .github/
    ├── ISSUE_TEMPLATE/          # task·analysis·data·bug
    ├── PULL_REQUEST_TEMPLATE.md # PR 작성 양식
    ├── copilot-instructions.md  # AI 보조 코딩 지침
    ├── skills/                  # 분야별 선택형 스킬
    └── workflows/               # 관리자용 수동 자동화
\`\`\`

## 2. 폴더별 사용 시점

| 경로 | 언제 사용하는가? |
|---|---|
| config/ | 직무·프로젝트 설정 확인 |
| scripts/ | 설치·반복 작업·CSV 인코딩 변환 |
| data/original/ | KOSIS 원본 보관 |
| data/metadata/ | 실제 수집한 표의 출처 기록 |
| data/processed/ | 분석용 변환·정제 파일 |
| src/ | 여러 직무가 공통 함수를 재사용 |
| analysis/01~06/ | 직무별 실제 분석 코드 |
| analysis/99_integration/ | 직무 결과 비교·통합 확인 |
| dashboard/ | 분석 결과 화면 |
| outputs/ | 표·그래프·보고서 |
| portfolio/ | 개인·팀 기여 기록 |
| docs/ | 사용법·규칙·시각자료 |
| .github/ | Issue·PR 템플릿·Actions·AI 지침 |

## 3. src의 사용·검토 구분

현재 기본적으로 사용하는 모듈은 config.py, console.py, team.py, data.py, analysis.py, visualization.py입니다.

backup_restore.py, collection.py, data_workspace.py, domain_assignment.py, repository.py는 과거 기능 보존용 모듈이 포함되어 있습니다. 신규 코드에서 무조건 import하지 말고 [코드 읽기 안내](code-reading-guide.md)에서 실제 함수와 사용 구분을 확인합니다. 물리적 삭제 여부는 의존성 검토 후 결정합니다.

예시:

\`\`\`python
from src.data import load_csv, safe_merge
\`\`\`

## 4. 현재 설치·검수 구성

- .python-version: Python 버전 기준
- requirements.txt: 실행에 필요한 패키지
- scripts/setup.bat / setup.sh: 가상환경 설치
- scripts/check_environment.py: Python·필수 패키지 확인
- scripts/setup_data_workspace.py: 데이터 폴더·현황
- scripts/convert_csv.py: CSV 인코딩 변환
- scripts/run_all.py --mode starter: 공통 시작 파일 실행

2026-12-16 결정으로 tests/, pytest/Ruff 전용 pyproject.toml, validate.yml CI는 제거 대상입니다. 이 문서는 테스트 스위트가 없는 현재 구조를 기준으로 합니다.

환경 관련 파일을 environment/ 폴더로 이동하는 변경은 아직 결정되지 않았으므로 현재 위치를 유지합니다.

## 5. 데이터 목록 주의

137개와 117개 후보 목록은 원본 대조 전까지 통합하거나 확정하지 않습니다. 실제 선택·다운로드한 통계표만 최소 메타데이터에 기록합니다. 후보 목록은 실제 관측값이나 분석 완료량이 아닙니다.

## 6. 추가 안내

- [팀 사용 설명서](team-manual.md)
- [팀 체크리스트](team-checklists.md)
- [코드 읽기·import 안내](code-reading-guide.md)
- [시각 자료 색인](visuals/README.md)
