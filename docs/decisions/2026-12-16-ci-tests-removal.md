# 2026-12-16 CI 및 테스트 제거 결정

## 결정 상태

- 요청자: 저장소 관리자
- 결정일: 2026-12-16
- 결정: CI와 tests를 모두 제거하고 필요해지는 시점에 새로운 기준으로 재구축
- 반영 대상: 현재 PR #56의 work/member-01
- main·브랜치 보호 설정·AGENTS.md는 변경하지 않음

## 변경 범위

1. .github/workflows/validate.yml 제거
2. tests/ 테스트 모듈 전체 제거
3. pytest/Ruff 전용 설정만 있는 pyproject.toml 제거
4. 기본 설치 의존성에서 pytest와 ruff 제거
5. README·설치 안내·PR 템플릿·포트폴리오 양식에서 현재 테스트/CI 실행 지침 제거
6. GitHub Actions의 관리자용 수동 설정 도구는 별도 기능으로 유지
7. scripts/run_all.py --mode starter는 테스트 프레임워크가 아니라 공통 시작 스크립트를 직접 실행하는 도구이므로 유지

## 보존 사항

- AGENTS.md 원문과 기존 규칙은 변경하지 않음
- work/member-01~work/member-06 고정 브랜치와 main 보호 설정 변경 없음
- Issue·Milestone·Project·Label·Project Workflow 변경 없음
- Python 3.13.8, CSV, VS Code, GitHub, Streamlit 환경 유지
- 실제 데이터·기존 분석 코드·포트폴리오 기록 보존
- main 직접 Push 금지 및 PR 통합 정책 유지

## 로컬 PC 보호

인수인계 검증 기록에는 기존 PC 작업 폴더에 수정된 파일 9개가 남아 있고 원격 브랜치와 차이가 있다고 기록되어 있습니다. 이번 작업은 GitHub 원격 work/member-01에서만 진행했으며 로컬 파일 덮어쓰기, 강제 Pull, reset, 삭제, 동기화를 수행하지 않았습니다. 로컬 9개 변경사항의 안전한 대조·동기화는 별도 작업으로 남깁니다.

## 영향

- PR 생성 시 GitHub Actions의 자동 Python 검사 결과는 더 이상 생성되지 않음
- pytest 실행 및 테스트 코드 기반 자동 회귀검사는 제공되지 않음
- 코드 변경 후 작성자가 직접 실행하고 데이터·출력·Dashboard를 확인해야 함
- 추후 테스트가 필요해지면 실제 분석 흐름과 팀원 사용 사례를 기준으로 테스트 범위·실행 방식·CI 도입 여부를 다시 설계

## AGENTS.md와의 정합성

AGENTS.md는 사용자 요청에 따라 원문을 그대로 보존합니다. 따라서 기존 문서에 있는 pytest·Ruff·tests 경로에 대한 지시는 삭제하지 않았습니다. 다만 2026-12-16 이후 현재 운영에서는 해당 테스트 체계가 제거되므로, 테스트 관련 문구는 재구축 전까지 실행하지 않습니다. 그 외 데이터·코드·협업·원본 보호 규칙은 계속 적용합니다.

## 검수 기준

- [ ] PR 브랜치에 validate.yml이 없음
- [ ] tests/ 경로가 없음
- [ ] pyproject.toml이 없음
- [ ] requirements.txt 및 requirements.in에 pytest/ruff가 없음
- [ ] 두 관리자용 수동 Workflow 파일이 보존됨
- [ ] AGENTS.md blob이 변경 전과 동일함
- [ ] main Ruleset 및 6개 고정 브랜치가 변경되지 않음
- [ ] README와 팀 매뉴얼이 현재 운영과 일치함
