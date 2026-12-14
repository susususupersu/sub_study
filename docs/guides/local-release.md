# 로컬 통합 검수 및 Release 준비

> 관리자·통합 담당자용 참고 문서입니다. 일반 팀원의 일상 작업은 [Git 협업 워크플로](git-workflow.md)를 따릅니다. 과거 특정 clean-start 브랜치에서 수행한 작업을 현재 절차로 재사용하지 않습니다.

## 1. 통합 전 검수

- 현재 브랜치·HEAD·원격·worktree 상태를 확인하고 미커밋 변경을 보존합니다.
- main에 통합할 PR의 base/head, 변경 파일, Issue 연결, 사람 리뷰, CI 상태를 확인합니다.
- main 직접 push, force push, 공유 이력 재작성은 하지 않습니다.
- 승인된 변경만 PR로 제출하고, 다른 팀원 1명 이상의 리뷰와 CI 4개 통과를 확인합니다.

## 2. 로컬 검수 명령

\`\`\`bash
python scripts/check_environment.py
python -m ruff check src scripts dashboard analysis tests
python -m pytest -q
python scripts/run_all.py --mode starter
python scripts/verify_snapshot.py --output-dir <저장소-외부-새-경로>
\`\`\`

Dashboard 변경이 있으면 통합 홈과 직무별 6개 페이지를 실제 실행해 확인합니다. 실제 승인 CSV가 없는 상태에서 통계 수치나 분석 성과를 만들어내지 않습니다.

## 3. Snapshot과 백업 구분

- \`verify_snapshot.py\`는 Git에 커밋된 소스 트리의 무결성을 확인하는 snapshot을 생성합니다.
- snapshot ZIP은 정확한 Git blob 바이트, commit ID, 파일별 SHA256을 기록합니다.
- main push 자동 snapshot의 보존 기간은 14일입니다. 장기 백업이나 데이터 복원본으로 간주하지 않습니다.
- 원본·비공개 후보·승인 데이터·Git 이력 백업은 [백업·복원 가이드](backup-restore.md)의 범위와 별도 보관 정책을 따릅니다.

## 4. Release 완료 조건

- 실제 팀원 PC·계정·동료 리뷰 검수
- 데이터 출처·권리·정의·모집단·단위·최신성 및 승인 CSV 검수
- 6개 직무 분석과 통합 결과 재현
- Dashboard 7개 페이지, 보고서, 발표, 포트폴리오 증거 검수
- 테스트·백업·복원 증거와 최종 승인

Release 생성·공개는 별도 승인 전 수행하지 않습니다.
