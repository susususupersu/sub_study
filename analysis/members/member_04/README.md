# 개인 작업 공간 — M4 전략기획 / 투자·혁신

- 이 폴더는 개인 실험·초안 코드 공간입니다.
- 공식 직무 분석은 `analysis/04_innovation/analysis.py`에서 진행합니다.
- 원본 CSV는 `data/original/04_innovation/`, 정제 CSV는 `data/processed/04_innovation/`에 둡니다.
- 개인 실험 코드나 미완성 파일은 공통 starter 실행에 포함하지 않습니다.
- 팀에서 재사용할 데이터 로더를 만들 때는 이 폴더에 `data_loader.py`를 추가합니다.
- 함수 이름은 회의 규칙에 따라 `M4_파일특징` 형식으로 작성합니다.

실제 표를 선정한 뒤 다른 팀원은 다음처럼 가져옵니다.

```python
from analysis.members.member_04.data_loader import M4_파일특징
```
