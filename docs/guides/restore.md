# 초기 환경 백업 및 재현
기본 협업은 GitHub Desktop Clone을 사용. ZIP은 네트워크 오류 등 복원용이며 Git 이력이나 공동 DB를 포함하지 않는다.
Actions > Starter source snapshot에서 성공 실행의 artifact를 받으면 source ZIP과 snapshot_manifest.json이 포함된다. 보관기간 14일. 성공 여부를 확인하기 전에는 검증된 백업으로 간주하지 않는다.
1. 별도 폴더에 ZIP을 풀고 manifest의 commit 및 SHA256을 대조한다. Windows PowerShell: Get-FileHash <ZIP경로> -Algorithm SHA256.
2. Python 3.12 후보 설치 후 Windows scripts\setup.bat 또는 bash scripts/setup.sh.
3. 프로젝트 .venv에서 python scripts/run_all.py --mode starter. 실제 데이터/개인 DB/키는 포함되지 않는다.
4. VS Code에서 .venv 커널 선택. 대시보드는 scripts\run_dashboard.bat 또는 bash scripts/run_dashboard.sh(로컬 접속만).
5. 정상 팀 협업은 ZIP 대신 저장소 Clone 후 Issue별 branch를 만든다. ZIP을 기존 작업 폴더 위에 덮어쓰지 않는다.
6. PostgreSQL 백업은 별도로 수행하며 신규 DB에 복원한다. 실제 공동 DB 개설/복원은 별도 승인.
