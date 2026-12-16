> **현재 기준 안내 (2026-12-16):** 아래 체크리스트는 과거 clean-start 구축·복구 기록입니다. 현재 팀 운영은 Python 3.13.8 단일 기준, 수동 KOSIS 수집, 최소 메타데이터 템플릿, 단일 CI, PR 작성자 직접 Merge로 간소화되었습니다. 과거의 3.12/3.13 병행, 동료 승인 1명, CI 4개, 137개 메타데이터 자동화 기록은 현재 요구사항이 아닙니다. 새 팀원은 [README](../../README.md)와 [첫 시작](../start-here.md)을 따르세요.

# 관리자용 착수 전환·정리 검수표

[Repository 구조도](../visuals/repository-architecture.md) · [GitHub 협업 흐름](../visuals/git-workflow.md) · [품질 게이트](../visuals/quality-gates.md)

> **현행 기준(2026-12-14):** main `e46190ec`. PR #44 최초 통합과 PR #46 운영 문서 현행화는 병합 완료. 최신 main CI는 [4/4 성공](https://github.com/susususupersu/sub_study/actions/runs/49131124315)입니다. 현재 고정 브랜치는 `work/member-01`~`work/member-06`이며, recovery/member-02~04 원격 refs는 백업·복원 검증 후 삭제되어 로컬 관리자 백업에만 보존합니다. 아래 날짜별 `tasks/member` 기록은 당시 변경 이력이지 현재 작업 지침이 아닙니다. Project #1의 19개 카드·5개 View·21개 필드·7개 Workflow(4개 활성)와 16개 열린 업무 일정 표시 검수는 완료했습니다.

목적: 최종 팀 운영 소스와 구축 과정의 임시 산출물을 분리한다. 기존 Git 이력, 사람의 기여, 복구 근거를 보존한다. 아래는 최초 통합의 검수 결과 및 남은 업무를 구분한 기록이며 새로운 원격 변경을 승인하는 문서가 아니다.

| 단계 | 실행 대상 및 완료 기준 | 경계 |
|---|---|---|
| 1 | 통합 PR 최신 CI 및 소스·문서·복원 검수 | 기존 승인 범위 |
| 2 | 6인 고정 브랜치 `work/member-01`~`work/member-06` 및 main 보호 규칙 | 현행 운영 기준 확인 완료 |
| 3 | Project #13/#45 직무·Priority, View, 16개 업무 일정 입력 | 실제 변경·검수 및 로드맵 일정 표시 완료; 세션 확인·계정/리뷰어 별도 |
| 4 | 최초 PR #44 사용자 예외 승인·병합·보호 복원 | 완료; 실제 동료 리뷰는 0건 |
| 5 | 병합된 main 새 Clone 및 기존 Python 환경에서 pytest·Starter·Dashboard 테스트 | 완료; 실제 팀원 신규 설치 별도 |
| 6 | 승인된 구형 PR 9개 종료 및 브랜치 10개 정리 | 완료; 나머지 역사 PR 6개 보존 |
| 7 | 승인된 로컬 실증 폴더 3개 정리 | 완료; 공유 가상환경·백업 보존 |
| 8 | 실제 6명 작업 환경 확인, 팀원 결과 0에서 시작 | 실제 팀 확인 |

## 보존 및 정리 대상

> 아래 날짜가 붙은 A~G 승인·tasks 이름공간 관련 문구는 당시 의사결정의 감사 기록입니다. 현재 브랜치 지침은 문서 하단의 2026-12-14 기준과 [Git 협업 워크플로](git-workflow.md)를 따릅니다.

- **유지:** README, AGENTS, 기능 소스·설정·CSV 계약·137개 후보 목록·테스트·CI·15개 스킬·설명서·정상 팀원 파일 및 양식. 합성 fixture는 실제 관측값이 아닌 테스트 코드로 유지한다.
- **원격 정리 결과:** 통합 PR #44 병합 후 head 자동 삭제 및 별도 승인된 기존 PR 9개 종료/브랜치 10개 삭제 완료. [역사 기록 색인](../decisions/archive/README.md)에는 이전 검토 시점의 원문을 보존한다. 나머지 6개 역사 PR도 2026-12-14 별도 승인 및 복구 검증 후 미병합 종료·해당 브랜치 삭제 완료.
- **현재 보존 상태:** main과 고정 브랜치 work/member-01~06(현재 원격 main과 work/member-02~06은 `e46190ec`; work/member-01은 문서 PR #47 진행 브랜치(정확한 head는 PR에서 확인)), 이미 병합된 팀원 PR, 태그·Release·Git 이력. member-03의 과거 독립 커밋 및 관련 이력은 관리자 PC의 비공개 검증 history.bundle에 보존하며 현재 원격 work/member-03 HEAD는 `e46190ec`이다. recovery/member-02~04 원격 refs는 2026-12-14 별도 승인 후 exact bundle·ZIP 복원 검증을 마치고 삭제했다. 로컬 관리자 백업은 [백업·복원 가이드](backup-restore.md)에 기록한다. 기존 notebooks/ 21개는 활성 트리에서 제외하고 이전 Git 이력 및 검증 백업에 보존한다.
- **로컬 정리 결과:** 승인된 실증 폴더 3개 및 공유 .venv Junction 링크 18개만 정리했다. 보고서·로그 24개 및 실제 공유 환경 2개 보존. 기타 경로는 별도 승인 전 삭제하지 않는다.
- **금지:** force push, reset/rebase로 공유 이력 재작성, 미승인 기존 PR 종료·브랜치 삭제, 타인 원본/비공개 자료 삭제, 계정/권한 임의 변경, 테스트 결과를 팀원 실제 기여로 기록.

## 최종 시작 검수

- [x] 새 main commit과 원격 ref 일치, 기존 팀원 이력 보존
- [x] 6인 이름공간 충돌 없음 및 원격 보호 규칙 확인
- [ ] 실제 계정·담당자 매핑 및 일반 동료 리뷰 경로 확인
- [x] 6인 시작 가이드·통합 설명서·파일 색인 접근 가능
- [x] 새 main Clone, 기존 두 Python 환경에서 pytest 124개·15 Starter·Dashboard 자동 검수
- [ ] 실제 6대 PC 독립 설치 및 수동 화면 확인
- [x] 초기 소스의 원본/후보 비공개 및 승인 게이트 검수, 실제 분석값 임의 생성 없음
- [x] 승인된 Project 직무 분류·View 표시 필드·16개 카드 일정 적용 및 보존 검수
- [x] 로드맵 화면 날짜 연결 및 16/16 일정 표시 확인
- [ ] 브라우저 세션 정상화·상태 표시 재확인, 실제 팀 계정 및 준비 상태 대조
- [x] 승인된 정리 전후 대상·근거·승인자·커밋·복구 기록 보존
- [ ] 사용자 최종 승인

팀 운영 착수와 4주 후 분석 프로젝트 완성/Release는 별도 단계다.


## 2026-12-13 실제 운영 전환 승인 명세 (당시 제안·이력)

현재 기본 브랜치 main, 공개 저장소, 3개 병합 방식 허용, 병합 후 head 자동 삭제 활성, Discussions 활성, Wiki 비활성. Ruleset 29011117은 main 삭제·non-fast-forward만 강제한다. 상세 branch protection API는 403, 실제 계정 권한 조회는 제한되어 있다. 관리자 UI에서 최종 대조한다. PR #44 본문에는 자동 Issue 종료 키워드가 없다. 현재 실제 동료 리뷰는 미확보다.

| 구분 | 추천 변경 및 실행 순서 | 승인 범위 |
|---|---|---|
| A | config/team.json의 6인 branch_prefix를 tasks/member-01~06으로 통일하고 문서·검수 계약·시뮬레이션을 함께 수정. 기존 work/member-03 및 recovery 참조 보존. 원격/로컬 이름 충돌 검수 | 2026-12-13 변경 승인 |
| B | main PR 필수, 승인 리뷰 1명 이상, 4개 validate 상태검사 필수, force push 및 삭제 차단 유지. 관리자 예외·실제 권한은 UI에서 확인하고 6인 계정 합의 후 별도 적용 | Ruleset 및 권한 명세; 계정/Owner 변경은 별도 |
| C | #6·#10 현행화 완료, 기존 #5는 닫힌 역사 기록으로 유지. Project #1의 #13 management, #45 finance/Normal, 날짜·상태·검수자 및 자동화는 실제 화면 재확인 후 정비. | Issue #6·#10 승인·반영; Project 실제 변경 별도 승인 |
| D | 이전 PR의 유효 기능·원문·독립 이력 보존 확인 후 중복/구형 PR을 닫기 후보로 분리. PR #33의 전체 설명 승계 미확정; #22/#34는 Project, #32는 역사적 원문, #37/#38은 계획/인수인계 보존 검토 | 명시된 PR 종료 및 브랜치 삭제 각각 승인 |
| E | notebooks/ 21개 역사 파일을 활성 트리에서 제외할지 결정. 필요 시 기존 Git 이력과 별도 검증된 bundle에서 복구 가능하게 하고 문서·테스트·색인 갱신 | 활성 트리 파일 제거 별도 승인 |
| F | 최신 CI·원본/이력 backup·사람 리뷰·이름공간/권한 확인 후 #44 병합. 병합 방식은 이력 보존을 우선하는 merge commit 추천; 자동 head 삭제가 켜져 있으므로 직전 ref 백업 필수. main tree와 승인된 통합 tree 대조 후 fresh clone 검수 | Ready 및 main 병합 별도 승인 |
| G | 승인된 임시 로컬 검수 Clone·로그·시뮬레이션만 경로/소유자/사용 중 여부/복원 증거 확인 후 정리. 공유 .venv junction 대상, 백업, 팀원 원본은 제외 | 경로별 삭제 별도 승인 |

정리 대상 원격 브랜치 및 PR 대응 (조회 당시 22개 브랜치, 16개 Open PR):

| 브랜치 | PR | 판단 |
|---|---|---|
| main | — | 필수 보존 |
| recovery/member-02, recovery/member-03, recovery/member-04 | — | 2026-12-14 복원·CRC·SHA256·Git blob ID 검수 후 원격 refs 삭제, 관리자 백업에만 이력 보존 |
| work/member-03 | — | 기존 팀원 이력 보존, 새 이름공간으로 충돌 회피 추천 |
| setup/six-role-integration | #44 | 통합 후 자동 삭제 가능, 직전 백업 |
| review/kosis-basic-metadata | #24 | 동일 blob 3/3, 정리 후보 |
| test/postgresql-16-18 | #25 | 제외된 DB 환경, 정리 후보 |
| feat/integrated-streamlit-overview | #26 | 현행 통합 Dashboard 대응, 검수 후 정리 후보 |
| fix/review-gated-kosis-import | #27 | 현행 CSV 승인 게이트 대응, 검수 후 정리 후보 |
| feat/python-313-support | #28 | 현행 Python 지원 대응, 검수 후 정리 후보 |
| fix/dashboard-approval-gate-v2 | #29 | #27 기반, 승인 게이트 대응 |
| test/kosis-metadata-evidence-reconciliation | #30 | #24 기반, 역사적 증거 검수 대응 |
| feature/catalog-completeness-audit | #31 | 현행 audit 기능 대응 |
| test/mixed-metric-standardization | #35 | 현행 혼합 단위 테스트 대응 |
| fix/dashboard-approval-gate | — | #27과 동일 SHA 7db6e0623a3b189b7bb1d7cd9c64b9e4d4303ea7 |
| fix/project-field-name-sync | #22 | Project 정비 후 판단 |
| docs/project-board-ui-verification | #34 | Project 역사적 검수 보존 |
| docs/kosis-2023-primary-source-evidence | #32 | 원문 근거 보존 |
| docs/repository-handbook-v1 | #33 | 62개 변경의 설명 승계 최종 대조 미완료 |
| docs/flexible-four-week-roadmap | #37 | 역사적 일정 보존 |
| docs/handover-v1.2-continuity | #38 | 역사적 인수인계 보존 |

위 대상의 이름과 PR 번호는 정리 후보이지 실행 승인이 아니다. 실제 변경 시 새로 읽은 ref SHA, PR 상태, 승인자, 보존 bundle의 refs 및 복원 검증을 대조한다. PR 종료와 브랜치 삭제는 각각 구분한다. 자동화 테스트·CI·검수 규칙을 흔적으로 간주하여 삭제하지 않는다. 공개 GitHub의 기존 커밋 기록을 지우기 위해 이력을 재작성하지 않는다.

## 2026-12-13 A·C 승인 실행 및 당시 잔여 실행 명세
A~G 선택 승인. A 이름공간 변경과 C Issue #6/#10 제목·본문 현행화만 실제 변경 범위이며 그 외 권한·Project·기존 파일 제거·PR 종료·브랜치 삭제·main 병합·로컬 삭제는 별도 승인 대상.
- A: 기존 work/member-03을 보존한 상태로 tasks/member-01~06 규격을 적용. 원격과 로컬에 tasks 상위 ref가 없음을 확인. 실제 작업 브랜치는 Issue 착수 후 팀원이 생성한다.
- B: 실제 CLI effective main rules는 deletion/non_fast_forward만, classic protection 404. 조직 Owner 6명/저장소 Admin 6명 확인. [관리자 명세](github-admin.md)의 PR/리뷰/CI 정책은 별도 적용 승인 대상이다.
- C: #6/#10 원격 제목·본문 수정과 이전 원문 보존 검증 완료. Project read:project 부족으로 최신 필드 조회 차단. [Project 검수 명세](project-board.md)에 후보 값과 유연 4주 날짜 제안 분리.
- D: 원격 22개 head 모두 기존 bundle mirror에서 동일 SHA 복원 가능 확인. 먼저 기능 대응이 확인된 #24,#25,#26,#27,#28,#29,#30,#31,#35를 종료 검토 후보로 분리한다. #29는 #27, #30은 #24의 stacked PR이므로 자식 PR 먼저 검토해야 한다. 브랜치 삭제는 종료와 별도이며 #27과 같은 SHA의 fix/dashboard-approval-gate도 분리한다. #22,#34는 Project 근거, #32는 원문 기록, #33은 62개 변경(32 경로 없음, 30 경로 존재; 의미 동등성 미확정), #37,#38은 일정/인수인계 근거이므로 보존 대기. 기존 팀원 브랜치 4개와 main, 태그는 제외. 정확한 SHA는 이전 archive 기록과 recovery bundle에 보존. 종료 전 실제 사람의 기여 및 최신 PR 상태 확인.
- E: notebooks/ 역사 파일 21개(15 ipynb, 6 README) 전수 원본 Git blob·bundle mirror·ZIP 바이트 일치 확인. 활성 트리 제외 승인 시 해당 21개만 추적 제거, 관련 색인·가이드·계약 갱신, 원본 commit 3b26b717a98a43ff42f6e64b0b2755975af18e20 및 bundle로 별도 복원. 이력 재작성 금지. 현재 파일 제거 0.
- F: PR #44 최신 head 및 main, CI, 사람 리뷰·승인, 자동 head 삭제 설정, 모든 remote refs 및 복원 확인. merge commit 추천(이력 보존), 실제 병합 별도 승인. 병합 전 예상 merge tree와 승인된 소스 트리 비교, 이후 main fresh clone 및 7 Dashboard 화면 확인. 실제 팀원 PC·계정·리뷰는 로컬 모의검수로 대체하지 않는다.
- G: Documents/GitHub 아래 sub_study_six_clone_validation_44012b3_20261212, sub_study_six_clone_validation_4e756e4_20261213, sub_study_six_clone_validation_ebb4fab_20261213 세 폴더의 보고서/해시/오류0 확인. 각각의 6개 .venv junction은 sub_study-v32-verify와 sub_study-v32-verify-py313의 공통 환경을 가리킨다. 정리 승인 시 보고서/CI 로그 별도 보존 확인, 사용 중 프로세스 확인, junction 링크만 제거하고 실제 공유 대상은 보존. 기존 backup/restore/source clone은 정리 후보에서 제외한다. 기타 구형 시뮬레이션과 확인되지 않은 폴더는 추가 조사 대상으로 유지. 삭제 0.

## 2026-12-13 B·E 실제 변경 승인 반영
- B: 기존 main Ruleset 29011117에 PR 필수, 승인 1명 이상, 새 검토 대상 커밋의 승인 무효화, 4개 CI 필수 및 최신 base 검수 추가. 기존 두 규칙 및 우회 예외 없음 유지. 실제 ruleset/effective rules 독립 GET 확인. main 및 계정 권한 불변.
- E: 사용자 승인 범위인 notebooks/ 21개(15 ipynb 및 6 README)만 활성 트리에서 제거. 이전 commit d1c4e2b0b399e75cf169641b6b0c0b17f6f4f754의 원본 blob과 별도 bundle mirror 및 source ZIP 전수 동일 확인 후 진행. 249개 활성 추적 파일 색인 대조. Git 이력 재작성 없음. 역사적 파일은 [이전 Git 트리](https://github.com/susususupersu/sub_study/tree/d1c4e2b0b399e75cf169641b6b0c0b17f6f4f754/notebooks) 및 보존 bundle에서 조회한다.
- 복원: 별도 새 폴더에 이전 history.bundle을 clone한 뒤 해당 commit을 detached checkout한다. 기존 운영 clone을 덮어쓰거나 notebook을 main에 재도입하지 않는다.
- 이번 승인 외 PR 종료, 기존 원격 브랜치 삭제, Project 변경, 계정 권한 변경, main 병합, 로컬 폴더 삭제는 하지 않는다.

## 2026-12-13 최종 통합 및 정리 실행 결과
- main 96df3f684cfc476630310e74037f5dd9cce99c6d, 예상 tree dc08c126e3bf3ace1d1e3b5ee586b9ba870873e1 일치. 최초 PR #44 예외 승인으로 병합 후 동료 승인 1명 즉시 복원. 실제 동료 리뷰 0건.
- [main CI 4/4](https://github.com/susususupersu/sub_study/actions/runs/49118176767), [snapshot 성공](https://github.com/susususupersu/sub_study/actions/runs/49118176752). 별도 Clone 249개 파일, 두 Python 환경에서 각 124 pytest 및 15 starter 통과. 신규 팀원 설치는 미검수.
- PR #29,#30,#24,#25,#26,#27,#28,#31,#35 종료, 관련 head 및 중복 fix/dashboard-approval-gate 삭제 완료. 기존 main/recovery/member-02~04/work/member-03 및 PR #22,#32,#33,#34,#37,#38 보존. 정리 직후 원격 11개, 열린 PR 6개.
- 기존 백업 및 정리 전 mirror/bundle, 소스 ZIP, PR 원문·댓글·검수 로그를 별도 로컬 보존. Project/계정 변경과 추가 병합은 승인 대상이다.

## 2026-12-14 Project 최종 정비 검수
- P1/P2/P3 및 P4의 카드 날짜 입력 완료(16개 카드, 32개 날짜). 기존 19개 카드/Issue 상태, 7개 Workflow, 팀원 담당자, main 및 보호 규칙 보존 확인.
- 남은 관리자 단계: 브라우저 세션 경고·상태 표시 차이 재확인, 실제 팀원 6대 PC·계정·담당자 배정, 실제 분석·동료 리뷰, 사용자 최종 운영 승인. PR #46은 이미 main에 병합되었으며 이후 일반 PR은 동료 리뷰와 CI 규칙을 적용한다.
- 기존 10개 구축 작업 중 로드맵 일정 표시 확인으로 기술 구축 기준 10개 완료. 브라우저 세션·상태 표시 재확인 및 실제 운영 승인과 분석 성과는 별도.

## 2026-12-14 고정 브랜치 운영 기준 — 최신
사용자 정정에 따라 work/member-01~06 고정 브랜치로 운영한다. 기존 tasks 이름공간 기록은 과거 이력이다. 현재 원격 work/member-03 HEAD는 `e46190ec`이며, 과거 독립 커밋 및 관련 이력은 관리자 PC의 비공개 검증 history.bundle에 보존한다. recovery/member-02~04 원격 refs는 2026-12-14 578개 Git blob의 독립 복원·ZIP CRC·SHA256·Git blob ID 검수 후 삭제했고, 관리자 PC의 별도 백업에서만 복구할 수 있다. 고정 브랜치는 병합 후 삭제하지 않으며 다음 작업 전 최신 main을 반영한다. 최초 배포 정비의 일시적 리뷰 예외는 종료되었으며 일반 PR은 동료 승인 1명과 CI 4개를 요구한다. 실제 팀원 계정·PC·분석 자료 확인은 별도다.
