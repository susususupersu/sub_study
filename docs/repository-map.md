# 저장소 구조

```text
sub_study/
├── README.md
├── AGENTS.md
├── CONTRIBUTING.md
├── .python-version
├── pyproject.toml
├── requirements.txt
├── config/                 # 6인 직무·프로젝트 설정
├── data/
│   ├── original/           # KOSIS 원본 CSV, 로컬 보존
│   ├── metadata/           # 실제 수집 표의 최소 목록
│   ├── reference/          # 출처·분류·선택적 매핑
│   └── processed/          # 정제 CSV
├── src/                    # 공통 Python 로더·정제·병합·분석
├── scripts/                # 설치·데이터 준비·실행 자동화
├── analysis/               # 직무별 6개 분석 + 통합 분석
├── dashboard/              # Streamlit 통합 홈 + 직무별 페이지
├── outputs/                # 표·그래프·보고서
├── portfolio/              # 개인 6명 + 팀 쇼케이스
├── tests/                  # 핵심 회귀·기능 테스트
├── docs/                   # 착수·데이터·Git·포트폴리오 안내
├── ai/                     # 선택형 AI 프롬프트·검토 기준
└── .github/                # Issue·PR 양식·CI
```

팀원은 주로 `config/team.json`, 본인 `analysis/NN_domain/`, `data/`, `outputs/`, `portfolio/member_XX/`를 사용합니다. 공통 기능 변경은 `src/`에서 수행합니다.
