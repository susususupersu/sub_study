# sub_study 저장소 구조 지도

기준: 2026-12-16 · 대상: work/member-01 최신 작업 트리  
실제 GitHub 트리: 352 entries · PR #56 미병합 상태

이 지도는 현재 작업 브랜치에 존재하는 구조를 기준으로 작성했습니다. 137개/117개 KOSIS 목록은 원본 대조 전이며, 현재 data/reference에는 전체 인벤토리가 없습니다.

## 1. 먼저 큰 덩어리로 이해하기

| 구분 | 폴더 | 언제 쓰나 |
|---|---|---|
| 환경 구축·운영 | .python-version, requirements.txt, pyproject.toml, .vscode/, config/, scripts/, docs/, .github/, tests/ | Clone 직후, 설치, 규칙 확인, 오류 점검 |
| 데이터 축적 | data/original/, data/metadata/, data/reference/, data/processed/ | KOSIS 표를 고르고 다운로드할 때부터 분석용 CSV를 만들 때까지 |
| 공통 기능 | src/ | 여러 직무에서 반복 사용하는 Python 함수 |
| 실제 분석 | analysis/01~06/, analysis/99_integration/ | 각자 EDA·통계 분석, 비교 가능한 결과 통합 |
| 개인 실험 | analysis/members/member_01~06/ | 개인 초안·실험. 공식 분석 파일과 구분 |
| 결과·서비스 | outputs/, dashboard/, portfolio/ | 표·그림·보고서, 화면, 개인·팀 기여 기록 |
| 선택형 보조 | ai/, .github/skills/ | AI를 쓸 때만 참고. 필수 실행환경 아님 |

.venv/는 각 PC에서 설치 스크립트가 만드는 가상환경입니다. Git 저장소에 올리지 않으며, 팀원마다 자기 PC에서 별도로 생성합니다.

## 2. 주석형 실제 폴더 트리

```text
sub_study/
├── README.md                       # 프로젝트 시작 안내
├── AGENTS.md                       # 코드·데이터·협업 공통 규칙
├── .python-version                 # Python 3.13.8 고정
├── requirements.txt                # 설치할 Python 패키지
├── pyproject.toml                   # Ruff·pytest 등 개발 설정
├── .vscode/                         # VS Code 권장 설정
├── config/
│   ├── team.json                    # 6인 직무·브랜치·담당 영역(계정은 미확정)
│   ├── project.yaml                 # Python·프로젝트 기본 설정
│   ├── data_schema.yaml              # 데이터 필드 규칙
│   └── plot_style.yaml               # 그래프 표시 기본값
│
├── scripts/                         # [환경/반복 작업] 설치·검사·폴더 준비·변환
│   ├── setup.bat / setup.sh          # Python 3.13.8 가상환경 설치
│   ├── check_environment.py          # Python·필수 패키지 확인
│   ├── setup_data_workspace.py       # 6개 직무 폴더·빈 메타데이터 생성/현황
│   ├── convert_csv.py                # 원본 CSV 인코딩 확인 후 processed에 새 파일 생성
│   ├── run_all.py                    # 공통 시작 스크립트 실행(개인 초안 제외)
│   └── run_dashboard.bat / .sh       # Dashboard 실행 편의 스크립트
│
├── data/                             # [데이터 축적] 원본→기록→정제
│   ├── original/                     # KOSIS 원본 CSV, 로컬 전용·수정 금지
│   │   ├── 01_structure/             # M1 원본
│   │   ├── 02_management/            # M2 원본
│   │   ├── 03_employment/            # M3 원본
│   │   ├── 04_innovation/             # M4 원본
│   │   ├── 05_market/                 # M5 원본
│   │   └── 06_finance/                # M6 원본
│   ├── metadata/
│   │   ├── dataset_register_template.csv # 실제 수집 표만 적는 빈 양식
│   │   └── dataset_register.csv      # init 실행 시 로컬에 생성되는 실제 수집 목록
│   ├── reference/
│   │   ├── mapping.template.yaml     # 복수 헤더·가로형 연도표 등 필요할 때만 복사
│   │   └── 01~06 직무 폴더           # 표 정의·분류·선택적 YAML 매핑
│   └── processed/                    # Python으로 변환·정제한 분석용 CSV
│       └── 01~06 직무 폴더
│
├── src/                              # [공통 Python 패키지] 다른 코드가 import해서 사용
│   ├── config.py                     # ROOT: 저장소 최상위 경로
│   ├── team.py                       # 6인 설정 읽기·검증
│   ├── data.py                       # load_csv(), safe_merge() 등 CSV 공통 기능
│   ├── analysis.py                   # preview_domain(): 직무별 CSV 미리보기
│   ├── visualization.py              # 한글 그래프 폰트 설정
│   └── 과거 모듈들                  # 자동수집·승인·백업; 신규 작업에서 사용 금지
│
├── analysis/                         # [실제 분석] 사람이 작성·실행하는 Python
│   ├── 00_environment.py             # 환경 확인용 시작 파일
│   ├── 00_data_setup.py              # 데이터 폴더·수집 현황 확인
│   ├── 01_structure/analysis.py      # M1 기업구조 분석
│   ├── 02_management/analysis.py     # M2 경영 분석
│   ├── 03_employment/analysis.py     # M3 고용·인재 분석
│   ├── 04_innovation/analysis.py     # M4 투자·혁신 분석
│   ├── 05_market/analysis.py         # M5 시장·성장 분석
│   ├── 06_finance/analysis.py        # M6 재무·회계 분석
│   ├── 99_integration/integration.py # 6개 분야의 비교 가능 데이터 통합
│   └── members/member_01~06/         # 개인 실험·공유 loader 모듈 공간
│
├── dashboard/
│   ├── app.py                        # 통합 홈
│   ├── components/                   # 공통 화면 함수
│   └── pages/                        # 직무별 6개 화면
├── outputs/
│   ├── 01~06 직무 폴더/              # 각자 표·그림·보고서
│   └── 99_integration/               # 통합 결과
├── portfolio/
│   ├── member_01~06/README.md        # 개인 질문·방법·결과·기여·증거
│   ├── team/                         # 팀 쇼케이스
│   └── template.md                   # 기록 양식
├── tests/                            # 핵심 기능·환경·Dashboard 검수
├── docs/                             # 시작·데이터·코드·Git·시각 안내
├── ai/                               # 선택형 프롬프트·검토 자료
└── .github/
    ├── ISSUE_TEMPLATE/                # 업무·버그·데이터 요청 양식
    ├── PULL_REQUEST_TEMPLATE.md      # PR 작성 양식
    ├── skills/                        # 선택형 개발·분석 스킬
    └── workflows/validate.yml        # Python 3.13.8 단일 CI
```

참고: data/original/의 실제 CSV는 .gitignore 대상입니다. data/processed/ CSV는 이용조건을 확인한 후에만 공유합니다. 위 트리는 핵심 경로를 설명한 축약 지도이며 352개 항목 전체 목록은 아닙니다.

## 3. setup 폴더와 실제 작업 폴더의 차이

### 처음 한 번 또는 환경이 바뀔 때
- .python-version, requirements.txt, pyproject.toml: 사용할 Python과 패키지 정의
- scripts/setup.bat: 각자 PC에 .venv/ 생성 및 패키지 설치
- scripts/check_environment.py: 설치 정상 여부 확인
- scripts/setup_data_workspace.py init: 직무별 원본·정제 폴더와 빈 수집 목록 준비
- config/: 6인 직무와 공통 설정

### 데이터를 모으고 분석할 때 매번
- data/original/: KOSIS 원본 보존
- data/metadata/dataset_register.csv: 실제 다운로드한 표의 출처·기간·모집단·단위·경로·이용조건 기록
- data/reference/: 복잡한 표만 선택적으로 YAML 매핑
- data/processed/: 분석에 사용할 변환·정제본
- analysis/01~06/: 실제 분석 코드
- outputs/: 분석 결과물
- dashboard/: 결과를 보여주는 화면
- portfolio/: 본인 기여와 증거

src/는 개인별 결과를 저장하는 곳이 아닙니다. 여러 분석 파일이 같은 함수를 가져다 쓰는 공통 코드 장소입니다.

## 4. 데이터가 쌓이는 순서

1. KOSIS에서 분석 질문에 필요한 통계표를 직접 선택합니다. 137개/117개 수량은 원본 목록 대조 전까지 확정하지 않습니다.
2. 원문에서 table_id, 통계표명, 기간, 모집단, 단위, 조사방법, 이용조건을 확인합니다.
3. CSV를 data/original/NN_domain/에 다운로드합니다. 원본 파일은 수정하거나 덮어쓰지 않습니다.
4. 실제 수집한 표만 data/metadata/dataset_register.csv에 한 행으로 기록합니다.
5. 복수 헤더·연도 가로형 등 추가 매핑이 필요한 경우에만 data/reference/mapping.template.yaml을 복사해 표별 YAML을 작성합니다.
6. scripts/convert_csv.py로 필요한 경우 UTF-8 변환본을 data/processed/NN_domain/에 만듭니다. 이 도구는 인코딩 변환이며 의미·단위·분류를 자동 정제하지 않습니다.
7. analysis/NN_domain/analysis.py에서 결측·중복·단위·분모·기간 등을 검토하고 EDA·통계 분석을 수행합니다.
8. 결과는 outputs/NN_domain/에 저장하고 Dashboard와 포트폴리오에 연결합니다.
9. 통합 분석은 모집단·기간·분류·단위·결합키가 비교 가능한 자료만 대상으로 합니다.

## 5. 무엇을 GitHub에 올리는가

| 자료 | 기본 원칙 |
|---|---|
| 코드·설정·README·테스트 | PR로 공유 |
| data/original/ 실제 CSV | 로컬 전용, Git 제외 |
| data/metadata/ 수집 목록 | 실제 수집한 표만 기록. 공개 가능한 출처 정보인지 확인 |
| data/reference/ YAML | 원문 확인 후 필요한 매핑만 공유 |
| data/processed/ CSV | 재배포 권리를 확인한 경우에만 공유 |
| outputs/ | 공개 가능한 집계 결과만 공유 |
| .venv/, .env | 절대 커밋하지 않음 |

## 6. 현재 사용하지 않는 과거 기능

src/collection.py, src/data_workspace.py, src/domain_assignment.py, src/repository.py, src/backup_restore.py 및 관련 구형 스크립트는 과거 자동수집·전체 후보 분류·승인 대장·백업 프로젝트용 흔적입니다. 현재 기본 흐름은 KOSIS 수동 다운로드와 최소 metadata, load_csv()·safe_merge() 중심입니다. 이 파일들은 의존성 검수와 별도 승인 전까지 삭제하지 않지만 새 팀원은 실행하거나 import하지 않습니다.
