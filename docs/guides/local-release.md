# 로컬 통합 검수 및 원격 반영 준비
2026-12-11 사용자 승인에 따라 clean-start 변경은 `setup/six-role-integration` 작업 브랜치에서 수행한다. main 직접 push, force push, 이력 재작성은 금지한다. 기존 브랜치와 PR은 기능별 대조 전 삭제·닫기·병합하지 않는다. 새 PR은 다른 팀원 리뷰와 CI를 거친 뒤 병합 여부를 결정한다.
로컬: setup, pytest, run_all, 후보 생성, Dashboard 7개 페이지, 스킬 계약, 파일 링크, 원본 해시 및 복원 확인.
최종: 6인 Windows/Linux 실측, 공식 자료 권리 및 실제 분석, 개인 기여, 발표/보고서, Release 별도 승인.

## Starter source snapshot
- Run \`python scripts/verify_snapshot.py --output-dir <new-outside-repository-path>\` using a verified Git checkout.
- The ZIP contains exact committed Git blob bytes, not working-tree EOL conversions or uncommitted edits. The manifest records the commit, archive SHA256 and every file SHA256. Existing output is not overwritten.
- Source-only snapshots reject tracked private data, generated data, secret paths and symlinks; approved project data and Git history are backed up separately. Automatic snapshot runs on main push; the artifact retention is 14 days, not permanent backup.
