# CSV/Python 데이터 백업·복원 운영 가이드

## 목적과 범위

관계형 DB 없이 Git 기반 CSV/Python 자료를 로컬에서 백업·복원하고, SHA256·파일 크기·CSV 행 수·열 구조를 확인한다. 원본 저장소를 덮어쓰거나 삭제하지 않는다.

## 기본 백업 범위

기본 create 명령은 다음 자료를 포함한다.

- data/metadata/: catalog, dictionary, manifest, merge_registry 및 검수 메타데이터
- data/reference/: 데이터 정의·매핑 파일
- data/processed/: README와 manifest에 등록된 승인 CSV 및 같은 이름의 JSON 증거 쌍
- data/original/: README만 포함

승인 CSV는 다음 조건을 모두 충족해야 한다.

1. manifest.csv에 dataset_id, path, downloaded_at, sha256, source_url, release_version가 기록되어야 한다.
2. path는 data/processed/ 아래의 CSV여야 한다.
3. catalog의 동일 dataset_id가 approved_for_analysis 상태여야 한다.
4. catalog usage_rights가 redistribution_allowed 또는 approved_for_publication이어야 한다.
5. manifest와 catalog의 source_url 및 SHA256이 일치해야 한다.
6. CSV와 JSON 증거의 dataset_id, 상태, 출력 해시, 행 수가 일치해야 한다.

승인되지 않은 CSV, manifest에 등록되지 않은 CSV는 기본 백업에서 제외한다. 현재 저장소의 manifest는 승인 데이터 행이 없으므로 실제 승인 관측값은 백업되지 않는다. 이는 데이터 누락이 아니라 현재 승인 데이터가 없다는 뜻이다.

## 선택적 비공개 백업

원본 자료와 비공개 후보는 기본 제외한다. 필요한 경우에만 명시적으로 선택한다.

- --include-raw: data/original/의 모든 파일 포함. 원본은 수정하지 않으며 SHA256·크기만 검증한다.
- --include-candidates: .work/candidates/의 비공개 후보 포함.

두 옵션을 사용한 ZIP은 로컬 전용으로 취급한다. 백업 ZIP은 암호화되지 않으므로 안전한 로컬 저장 위치에 보관하고 GitHub·공개 저장소에 올리지 않는다.

## 실행

PowerShell에서 저장소 루트 기준으로 실행한다. 출력 ZIP과 복원 경로는 저장소 밖의 새 경로여야 하며 기존 파일/폴더를 덮어쓰지 않는다.

### 1. 기본 백업

    $ARCHIVE = "$env:USERPROFILE\sub_study_csv_backup.zip"
    python scripts/backup_restore_csv.py create --archive "$ARCHIVE"

### 2. 무결성 검증

    python scripts/backup_restore_csv.py verify --archive "$ARCHIVE"

### 3. 새 위치로 복원

    $RESTORE = "$env:USERPROFILE\sub_study_csv_restore"
    python scripts/backup_restore_csv.py restore --archive "$ARCHIVE" --destination "$RESTORE"

### 4. 원본 및 후보까지 포함해야 하는 경우

    $PRIVATE_ARCHIVE = "$env:USERPROFILE\sub_study_csv_private_backup.zip"
    python scripts/backup_restore_csv.py create --archive "$PRIVATE_ARCHIVE" --include-raw --include-candidates
    python scripts/backup_restore_csv.py verify --archive "$PRIVATE_ARCHIVE"

## 검증 및 안전 동작

- 백업 전 manifest/catalog 승인·권리·출처·해시·증거를 검사한다.
- 모든 백업 파일의 크기와 SHA256을 기록한다.
- UTF-8-SIG 또는 CP949 CSV의 행 수와 열 구조를 기록하고 복원 후 다시 대조한다.
- data/original/의 원본 CSV는 원형 보존을 위해 파싱·재인코딩하지 않고 바이트 해시와 크기만 확인한다.
- ZIP 내부 경로 traversal, 중복 경로, 심볼릭 링크, 목록에 없는 파일, 해시 불일치를 거부한다.
- 복원은 새 임시 폴더에서 검증한 뒤 새 목적지로 이동한다. 목적지가 이미 존재하면 중단한다.
- 원본 저장소 파일을 수정·삭제하지 않는다. SQL/PostgreSQL/관계형 DB는 사용하지 않는다.

## 현재 저장소 기준 검수 상태

- manifest 승인 데이터: 0건
- 실제 KOSIS 관측값: 0건
- 기본 백업은 메타데이터·참조 정의·README를 대상으로 하며, 승인된 processed CSV는 manifest 등록 후에만 포함된다.


## 2026-12-14 Git 이력·복구 브랜치 별도 백업 검증

> 이 항목은 위 CSV/Python 데이터 백업과 별개인 **Git 이력 복구용 관리자 백업**입니다.

- 관리자 PC의 \`sub_study_recovery_cleanup_20261214_e46190e\` 폴더에 \`history.bundle\`, 복원 검증 저장소, 직무별 exact Git blob ZIP 및 manifest를 별도 보관합니다.
- \`history.bundle\` SHA256: \`d39f3c7e9d084addc4c7ef5f87844a4d4aeae170cd533194ae0fbaf76e92af04\`.
- \`git bundle verify\` 성공, \`git bundle list-heads\`에서 36개 refs 확인, 복원 저장소의 \`git fsck --full --no-reflogs\` 오류 없음.
- 복원 저장소에서 다음 세 recovery HEAD와 tree를 확인했습니다.
  - member-02: commit \`cc51b277cda11bbf64db31f36d8b0afeccaefc95\`, 193개 파일 검증, exact blob ZIP SHA256 \`e6e1f06b93933eb29821ffc76670edbbafe27c28203c20379769a29bc7d784f4\`.
  - member-03: commit \`c55a6667073eeddb1f3ef93ef6f31745984e1209\`, 193개 파일 검증, exact blob ZIP SHA256 \`8fa88685512f0da55919c07c7dac1d8a9d7c3ada642bf5ec9beb3a6e6a7c7ffb\`.
  - member-04: commit \`64fa3b85b3f1af8c7c4ccb420b35932fcb570f19\`, 192개 파일 검증, exact blob ZIP SHA256 \`fc3e439419424eb2da90f7e861a573db48984ae33b8e6450f532e371b856b221\`.
- \`member-02_recovery.zip\`은 과거 줄바꿈 변환본으로 exact backup으로 인정하지 않습니다. 위의 \`member-02_exact_git_blobs.zip\`을 정확한 바이트 보존본으로 사용합니다.
- \`recovery/member-02\`~\`recovery/member-04\` 원격 refs는 위 백업·복원 검증 후 삭제되었습니다. 현재 GitHub 원격 브랜치가 아니라 로컬 관리자 백업에 보존된 복구 자료입니다.
- 복원 저장소와 ZIP은 암호화되지 않은 관리자 전용 자료입니다. 공개 저장소·팀 공유 폴더에 업로드하지 않습니다. 새 폴더에서 복원하고 실제 원격 refs 재생성·push는 별도 사용자 승인을 받은 뒤 진행합니다.
