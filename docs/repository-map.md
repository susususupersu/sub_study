# sub_study 저장소 구조 지도

기준: 2026-12-16 · 대상: `work/member-01` · PR #56 미병합  
GitHub 재귀 트리: **360 entries(파일·폴더 항목 합계)**. 코드 파일 수가 아닙니다.

## src/ 공통 Python 패키지
- `src/config.py`: `ROOT`, 저장소 최상위 경로
- `src/console.py`: `ensure_console_encoding()`, 한국어 콘솔 출력 인코딩 보정
- `src/team.py`: `load_team_config()`, `member_for_domain()`
- `src/data.py`: `load_csv()`, `safe_merge()` 등
- `src/analysis.py`: `preview_domain()`
- `src/visualization.py`: `configure()`
- 과거 모듈: `backup_restore.py`, `collection.py`, `data_workspace.py`, `domain_assignment.py`, `repository.py`. 신규 분석에서 import하지 않음.

