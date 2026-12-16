# Python 모듈 안내

## 현재 사용하는 모듈
- `config.py`: 저장소 루트와 경로
- `console.py`: 한국어 콘솔 출력 인코딩 보정
- `team.py`: 6인 직무·브랜치 설정과 검증
- `data.py`: CSV 읽기·인코딩 처리·안전한 DataFrame 병합
- `analysis.py`: 직무별 데이터 미리보기와 기본 요약
- `visualization.py`: 공통 시각화 보조

## 과거 구현 — 현재 기본 흐름에서 사용하지 않음
- `backup_restore.py`: 백업·복원 별도 프로젝트로 분리
- `collection.py`: KOSIS 자동 탐색·수집 대신 수동 다운로드
- `data_workspace.py`: 복잡한 metadata 작업대 대신 최소 dataset register 사용
- `domain_assignment.py`: 137개 사전 자동 분류 대신 팀원이 실제 표를 선택
- `repository.py`: 승인 대장·후보 발행 대신 PR 작성자 직접 Merge와 단순 CSV 작업

이 파일들은 기존 이력과 종속성 확인을 위해 현 트리에 남아 있을 수 있습니다. 신규 코드에서는 import하지 마세요. 추후 팀 구조 검토 후 별도 정리합니다.
