# 07. Code Reading Guide — 주석·Docstring·코드 읽는 법

이 문서는 Python/SQL/YAML 코드를 처음 보는 팀원이 **어떤 파일을 먼저 열고, 함수와 변수의 의미를 어떻게 읽고, 안전하게 실행·수정하는지** 설명합니다. 소스 코드에는 한국어 주석과 Docstring을 추가하고, 실행 로직은 별도 변경하지 않는 원칙을 적용합니다.

## 1. 코드 읽기 순서

| 순서 | 먼저 열 파일 | 확인할 내용 |
|---|---|---|
| 1 | `README.md`, `docs/README.md` | 프로젝트 목표·문서 위치 |
| 2 | `docs/repository-map.md` | 파일이 어디에 있고 무슨 책임인지 |
| 3 | `docs/data-architecture.md` | 데이터가 어디서 와서 어디로 가는지 |
| 4 | `scripts/check_environment.py` | PC의 Python·라이브러리 상태 |
| 5 | `src/common/paths.py` | 저장소 루트 경로 기준 |
| 6 | `src/collection/` | KOSIS 목록·API 수집 |
| 7 | `src/preprocessing/` | 원본 데이터 변환·검증 |
| 8 | `src/common/local_import.py` | 검수 후보의 로컬 DB 적재 |
| 9 | `src/common/reviewed_query.py` | 승인된 표의 읽기 전용 조회 |
| 10 | `dashboard/app.py` 및 `dashboard/components/common.py` | Streamlit 화면 |
| 11 | `tests/` | 함수의 기대 동작과 경계조건 |
| 12 | `scripts/run_all.py` | 전체 테스트·Notebook 실행 |

처음부터 모든 파일을 순서 없이 읽기보다, 실제 데이터가 이동하는 경로를 따라가면 이해하기 쉽습니다. 실제 입력·출력과 실행 예제는 [08. Code Examples](code-examples.md)를 참고하세요.

## 2. 주석을 읽는 방법

소스에서 사용하는 주석 형태:

| 표기 | 의미 |
|---|---|
| `# ...` | 바로 아래 코드의 목적, 주의점, 처리 순서를 설명 |
| `"""..."""` | 모듈·함수·클래스의 목적과 입력/출력/제한을 설명하는 Docstring |
| `TODO` | 아직 구현·확인해야 하는 작업 |
| `TBD` | 담당자/분석질문/정의 등이 아직 결정되지 않음 |
| `synthetic` / `TEST_ONLY` | 학습·테스트용 합성 데이터이며 공식 통계가 아님 |
| `candidate` / `pending` | 검수 전 후보 상태. 분석 승인 데이터가 아님 |
| `approved` | 명시된 승인 게이트를 통과한 항목에만 사용 |

주석은 코드의 현재 동작을 설명하는 안내입니다. 주석과 실제 코드가 다르면 실제 실행 코드와 테스트를 기준으로 불일치를 Issue로 남기고 문서를 함께 고칩니다.

## 3. Python의 함수 읽기

예시:

```python
def standardize(frame, mapping, constants, missing_codes):
    """원본 열을 명시적 매핑에 따라 표준 관측 스키마로 변환합니다."""
    ...
```

- `def`: 함수를 정의합니다.
- `frame`: 원본 CSV를 읽은 pandas DataFrame입니다.
- `mapping`: 표준 필드와 원본 열 이름의 대응표입니다.
- `constants`: 표 전체에 적용할 확인된 메타정보입니다.
- `missing_codes`: 원본 결측 코드와 결측 사유의 대응표입니다.
- 반환값: 표준 관측 스키마에 맞춘 새 DataFrame입니다.
- 예외: 필수 필드·연도·키·숫자·결측 규칙이 맞지 않으면 중단합니다.

함수 호출은 정의부와 실행부를 구분해서 읽습니다. 함수 안의 들여쓰기 블록은 함수 호출 시 실행되며, `return`은 호출한 위치에 결과를 돌려줍니다.

## 4. 핵심 데이터 흐름을 따라 읽기

```text
KOSIS API
  ↓ src/collection/kosis.py
JSON 응답
  ↓ src/collection/catalog.py
통계표 목록 후보
  ↓ 사람이 원문·모집단·단위·이용조건 검수
catalog.csv / mapping YAML
  ↓ scripts/prepare_data.py
  ├─ src/preprocessing/wide.py       가로형 연도 열을 세로형으로 변환
  ├─ src/preprocessing/standardize.py 표준 필드·결측 규칙 적용
  └─ src/preprocessing/validation.py 해시·키·병합 검증
새 CSV 후보 + JSON 증빙
  ↓ 사람이 후보 검토 후 명시적 승인
src/common/local_import.py
  ↓ localhost 개발 DB만
PostgreSQL core.observation
  ↓ src/common/reviewed_query.py
읽기 전용 조회
  ↓ dashboard/components/common.py
Streamlit 화면
```

**중요:** 목록 수집은 실제 수치 데이터 수집이 아닙니다. 실제 통계표의 정의·모집단·단위·분류·이용조건을 확인하지 않은 상태에서 후보를 승인 상태로 바꾸면 안 됩니다.

## 5. 자주 보는 변수와 함수

| 이름 | 의미 |
|---|---|
| `ROOT` | 저장소 최상위 폴더 경로 |
| `KEY` | 관측값을 고유하게 식별하는 키 필드 목록 |
| `FIELDS` | DB/CSV에 저장할 표준 관측 필드 |
| `mapping` | 원본 CSV 열과 표준 필드의 명시적 대응 |
| `constants` | 확인된 표 단위 메타정보 |
| `missing_codes` | 원본의 결측 기호와 이유 |
| `frame` | pandas DataFrame. 표 형태 데이터 |
| `approved` | 사람 검토 승인 여부를 명시하는 인자 |
| `sha256_file()` | 파일 내용의 해시값을 계산 |
| `validate_observations()` | 필수 열·키·결측 규칙 검사 |
| `checked_merge()` | 승인된 키에 대한 1:1 병합 검증 |
| `engine()` | 로컬 .env 설정으로 SQLAlchemy 엔진 생성 |
| `domain_page()` | Streamlit 분야 공통 화면 함수 |

## 6. SQL을 읽는 순서

```sql
SELECT year, dimension_key, metric_code, unit, value
FROM core.observation
WHERE table_id <> 'TEST_ONLY'
ORDER BY year, dimension_key, metric_code;
```

1. `SELECT`: 결과로 보여줄 열을 지정합니다.
2. `FROM`: 데이터를 읽을 테이블/뷰를 지정합니다.
3. `WHERE`: 필요한 행만 필터링합니다.
4. `ORDER BY`: 결과 정렬 순서를 정합니다.

JOIN·GROUP BY를 추가할 때는 단위·분모·집계 수준과 조인 카디널리티를 먼저 확인합니다. 단순히 열 이름이 같다는 이유로 서로 다른 통계표를 JOIN하지 않습니다.

## 7. 설정 YAML 읽기

- `config/project.yaml`: Python 후보 버전, 유의수준 후보, 프로젝트 상태 및 분야.
- `config/data_schema.yaml`: 표준 관측 필드 및 병합 승인 정책.
- `config/plot_style.yaml`: 그래프 기본 크기·해상도·한글 글꼴 후보.
- `tests/fixtures/*mapping.yaml`: 테스트용 CSV의 열 매핑 사례.

YAML의 키 이름은 코드에서 읽는 이름과 정확히 일치해야 합니다. 들여쓰기·콜론·문자열 따옴표를 임의로 바꾸지 않습니다.

## 8. 안전하게 실행하는 방법

### 읽기 전용 확인부터

```bash
python scripts/check_environment.py
python -m pytest
```

### 합성 데이터로 연습

```bash
python scripts/prepare_data.py --input tests/fixtures/synthetic_flat.csv --mapping tests/fixtures/synthetic_mapping.yaml --output-name learning_demo_v1.csv
```

이 명령은 실제 KOSIS 데이터가 아닌 합성 입력으로 새 후보를 생성합니다. 같은 이름의 파일이 있으면 덮어쓰지 않으므로 다른 버전 이름을 사용합니다.

### 실제 데이터/DB 관련 작업

실제 통계표 수집, 후보 승인, 로컬 DB 적재, 공동 DB 접근, 스키마 변경은 각각 별도 검수·승인 절차를 따릅니다. `.env`, API 키, 비밀번호는 화면·로그·Issue·PR에 붙이지 않습니다.

## 9. 수정 가능한 영역과 주의할 영역

| 파일/영역 | 초보자 권장 | 주의사항 |
|---|---|---|
| `docs/` | 문서 보완·오탈자 수정 | 실제 동작과 일치시킬 것 |
| `tests/fixtures/` | 합성 실습 입력 확인 | 공식 통계처럼 사용 금지 |
| `notebooks/` | 사본에서 학습·분석 | 원본 데이터 덮어쓰기 금지 |
| `config/` | 의미를 이해한 뒤 변경 | 여러 스크립트·테스트에 영향 |
| `src/preprocessing/` | 기존 테스트 확인 후 수정 | 표준 스키마·데이터 값 영향 |
| `src/common/` | 담당자 리뷰 후 수정 | DB 연결·쓰기·권한 영향 |
| `database/schema/` | SQL 읽기/실습 | 공동 DB DDL은 별도 승인 |
| `.github/workflows/` | 동작 원리 학습 | 외부 서비스/조직 권한/배포 영향 |
| `.env` | 개인 PC에서만 사용 | Git 커밋·공유 금지 |

## 10. 주석 작성 표준

새 코드 및 수정 코드에 다음을 적용합니다.

- 모듈 첫 부분: 이 파일의 책임과 사용 목적.
- 함수/클래스: 목적, 입력 인자, 반환값, 예외/부작용.
- 복잡한 블록: 왜 이 순서인지, 어떤 오류를 방지하는지.
- 보안/데이터 보호: 키·DB·원본·덮어쓰기 관련 경계.
- 사용법: 실제 실행 명령 또는 호출 위치를 연결.
- 금지: 코드 한 줄마다 같은 내용을 반복하는 주석, 사실과 다른 주석, 변경 후 갱신되지 않은 설명.

## 11. 실제 함수 호출과 결과 확인

개념 설명만으로 함수 사용법을 추측하지 않도록, 저장소 테스트 fixture와 실제 함수 시그니처를 연결한 [Code Examples](code-examples.md)를 별도로 제공합니다. Flat CSV 표준화, 다중 헤더 wide→long 변환, 1:1 병합, 분야 결과 통합, 후보 증빙 및 DB 승인 게이트를 입력·처리·출력 순서로 확인할 수 있습니다.

## 12. 코드 수정 후 검수

1. 변경 전후 diff를 확인합니다.
2. 의도하지 않은 실행 로직 변경이 없는지 확인합니다.
3. 관련 단위 테스트를 실행합니다.
4. `python scripts/run_all.py --mode starter`로 전체 스타터 테스트를 실행합니다.
5. Notebook을 위에서 아래로 재실행합니다.
6. 실제 데이터·DB를 건드리지 않았는지 확인합니다.
7. PR에 변경 범위, 실행 명령, 통과/미검증 항목을 기록합니다.

관련 문서: [Development Guide](development-guide.md), [Data Architecture](data-architecture.md), [Workflow Guide](workflow-guide.md), [검수 대장](qa.md).
