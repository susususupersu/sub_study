# sub_study 팀 사용 설명서

## 프로젝트 목표
6명이 KOSIS 중견기업 통계를 직무별로 분석하고, 비교 가능한 결과를 통합해 Dashboard·보고서·발표·포트폴리오를 만듭니다.

## 기술 구성
VS Code · Python 3.13.8 · CSV · Git/GitHub · Streamlit. Jupyter, SQL/PostgreSQL, 공통 로컬 AI, 초기 ML은 사용하지 않습니다.

## 데이터 흐름
```text
KOSIS 표 선택 → CSV 수동 다운로드 → 원본 보존
→ 최소 메타데이터 기록 → Python 정제·EDA
→ 직무별 분석 → 통합 분석 → Dashboard·보고서·Portfolio
```

## 폴더 역할
- `config/`: 6인 직무와 공통 설정
- `data/original/`: 원본 CSV, 로컬 전용
- `data/metadata/`: 실제 수집 표의 최소 목록
- `data/processed/`: 정제 CSV
- `src/`: 공통 로더·정제·병합·분석 함수
- `scripts/`: 환경·폴더·CSV 변환 자동화
- `analysis/`: 직무별 6개 분석과 통합
- `dashboard/`: Streamlit 홈과 직무별 페이지
- `outputs/`: 표·그래프·보고서
- `portfolio/`: 개인·팀 기여 기록

## 기본 실행
```powershell
.\scripts\setup.bat
.\.venv\Scripts\python.exe scripts/setup_data_workspace.py init
.\.venv\Scripts\python.exe scripts/setup_data_workspace.py status
.\.venv\Scripts\python.exe scripts/run_all.py --mode starter
.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py
```

## GitHub 운영
본인 고정 브랜치 `work/member-01`~`work/member-06`에서 작업하고 PR로 main에 통합합니다. 작성자가 자기 PR을 직접 Merge할 수 있습니다. 동료 리뷰와 CI는 권장·참고 사항이며 필수 병합 조건은 아닙니다. main 직접 Push, Force Push, 공유 이력 재작성, 타인 브랜치 변경은 금지합니다.

## 포트폴리오
개인 README에 분석 질문, 데이터 출처·기간·단위, 방법, 결과, 본인 기여, 한계, Issue/PR/Commit 증거를 기록합니다. LLM은 초안 작성만 돕고 실제 결과와 기여는 본인이 검증합니다.
