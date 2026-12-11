# 지금 바로 시작하기
현재 초기 환경 구축본. 첫 번째 주에 아래 업무부터 진행한다. 팀원 배정은 킥오프 후.
- [#5 킥오프](https://github.com/susususupersu/sub_study/issues/5)
- [#6 GitHub 운영 설정](https://github.com/susususupersu/sub_study/issues/6)
- [#7 환경 실증](https://github.com/susususupersu/sub_study/issues/7)
- [#8 PostgreSQL](https://github.com/susususupersu/sub_study/issues/8)
- [#9 KOSIS 전수 목록](https://github.com/susususupersu/sub_study/issues/9)
- [#10 데이터 수집](https://github.com/susususupersu/sub_study/issues/10)
- [#11 공통 전처리 및 DB](https://github.com/susususupersu/sub_study/issues/11)
- [#12 구조](https://github.com/susususupersu/sub_study/issues/12) / [#13 경영](https://github.com/susususupersu/sub_study/issues/13) / [#14 고용](https://github.com/susususupersu/sub_study/issues/14) / [#15 혁신](https://github.com/susususupersu/sub_study/issues/15) / [#16 시장](https://github.com/susususupersu/sub_study/issues/16)
- [#17 통합](https://github.com/susususupersu/sub_study/issues/17) / [#18 대시보드](https://github.com/susususupersu/sub_study/issues/18) / [#19 보고서](https://github.com/susususupersu/sub_study/issues/19) / [#20 최종 검수](https://github.com/susususupersu/sub_study/issues/20)
첫날: Clone, 설치 및 환경 검사, Git 실습, KOSIS 공식 목록화 시작. 팀원별 실측 환경을 기록하고 분야별 분석 계약을 확정하기 전 실제 데이터의 병합 금지.

## 코드 읽기·실습 자료
처음 코드를 읽는 팀원은 [문서 허브](README.md) → [코드 읽기 안내](code-reading-guide.md) → [함수별 입력·출력 예제](code-examples.md) 순서로 확인합니다. 예제는 합성 fixture 기반이며 실제 KOSIS 통계가 아닙니다.

## 첫날 실행 확인 (실제 데이터 불필요)
- Windows: 저장소 루트에서 scripts\setup.bat, 이후 .venv\Scripts\python.exe scripts\run_all.py --mode starter.
- macOS/Linux: bash scripts/setup.sh, 이후 .venv/bin/python scripts/run_all.py --mode starter.
- 대시보드: scripts\run_dashboard.bat 또는 bash scripts/run_dashboard.sh. 합성 실습 체크박스로 필터/그래프 확인.
- [복원 가이드](guides/restore.md). ZIP은 복원용, 정상 협업은 Clone.
- 팀원별 환경 실측은 #7, 실제 표 목록은 #9, 공동 DB 승인은 #8에서 진행.

## 실제 데이터 착수 전
[최신 초기 환경 배포](https://github.com/susususupersu/sub_study/releases) · [실제 데이터 착수 순서](guides/data-start-gate.md) · [KOSIS 통계 활용·공개 기준](guides/data-rights.md).

## 팀원 업무 시작 순서 및 현재 진행 가능 범위
| 시작 단계 | 지금 가능한 일 | 다음 단계 진입 조건 |
|---|---|---|
| 공통 환경 | Clone, 설치, 합성 실습, Git 연습 | 5인 실제 PC 증빙 (#7) |
| 데이터 조사 | 81개 화면 목록 대조, 공식 목록받기 | 11개 분류 전수 목록, 공식 ID, 자료 정의 (#9) |
| 데이터 수집 | 대표 통계표 조회 및 다운로드 준비 | 실제 파일/권리/원문 검수 (#10) |
| 분야 분석 | 분석 틀 및 코드 실습 | 전체 목록 확인, 담당자 및 질문 합의 (#12~16) |
| 통합 | 합성 전처리/SQL/대시보드 실습 | 검수된 실데이터·병합 계약 및 공동 DB 승인 (#8, #11) |
| 업무 관리 | Issues, Milestones, Labels로 추적 | 조직 Projects 및 관리자 설정 확인 (#6) |
조직 Project 설정을 완료하기 전에도 [열린 Issues](https://github.com/susususupersu/sub_study/issues)와 [Milestones](https://github.com/susususupersu/sub_study/milestones)로 업무 진행이 가능하다. 별도의 중복 업무 저장소나 외부 서비스는 개설하지 않는다. v0.1.1은 초기 환경 검수본이며 실제 분석 완료본이 아니다.
