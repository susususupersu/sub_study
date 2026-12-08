# GitHub 공동 작업
1. GitHub Desktop에서 main 선택, Fetch origin/Pull origin. 변경사항이 남아 있으면 먼저 커밋하거나 별도 보관.
2. Issue 생성/선택, Branch > New branch: analysis/번호-topic 등. 개인 장기 branch 금지.
3. 지정된 분야 파일 수정. 동일 노트북은 한 번에 한 명만 수정. 공통 설정/스키마 변경은 사전 협의.
4. 환경 검사/pytest/노트북 Restart & Run All. Notebook 출력 지우고 저장한 뒤 변경사항 검토. 비밀번호·원본·생성물 업로드 금지.
5. Commit 제목 feat/fix/data/docs/test/chore: 내용. Push origin. Create Pull Request; 본문에 Closes #번호.
6. 다른 팀원 1명 이상 리뷰 및 실제 실행. 자동검수 통과 후 누구나 병합 가능. Squash 우선. 직접 main push, force push, main 삭제 금지(초기 구축 1회 제외).
7. 충돌 시 최신 main을 작업 branch로 merge하고 충돌 내용 확인. 노트북은 담당자와 셀 단위 비교, 수정 후 재실행. reset --hard/force push 금지. GitHub Desktop에서 변경/충돌 확인.
8. 병합 후 main pull, 완료 branch 정리. Issue와 증빙 갱신.

