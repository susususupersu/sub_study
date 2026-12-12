# reference

KOSIS 원문 구조를 확인한 후 표별 mapping YAML을 보관합니다.

- mapping.template.yaml은 공통 템플릿입니다.
- 6개 직무별 하위 폴더에 통계표별 YAML을 생성합니다.
- python scripts/setup_data_workspace.py mapping-template --dataset-id <dataset_id> 명령으로 선택한 통계표의 매핑 초안을 생성할 수 있습니다.
- 자동 생성된 초안은 placeholder를 포함하며 실행 가능한 매핑이 아닙니다.
- 실제 원본 헤더, 단위, 모집단, 분류 버전, 결측코드를 확인한 후 사람이 완성해야 합니다.
