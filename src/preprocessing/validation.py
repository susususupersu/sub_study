import hashlib
from pathlib import Path

def sha256_file(path):
    """파일 바이트 전체의 SHA-256 해시를 반환합니다. 파일 변경 여부 대조에 사용합니다."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def checked_merge(left, right, keys, approved=False):
    """승인된 병합 키로 두 표를 1:1 outer merge하고 출처 행을 표시합니다.

    모집단·단위·집계수준 등 통계적 적합성은 merge_registry에서 먼저
    확인해야 합니다. 이 함수는 코드 수준의 키/카디널리티만 검사합니다.
    """
    if not approved:
        raise ValueError("Check merge_registry and statistical compatibility first")
    for frame in (left, right):
        if frame[keys].isna().any().any() or frame.duplicated(keys).any():
            raise ValueError("Missing or duplicate join key")
    # validate='one_to_one'은 키 중복으로 행이 폭증하는 다대다 병합을 차단합니다.
    # indicator=True는 left_only/right_only/both로 미매칭 현황을 보여줍니다.
    return left.merge(right, on=keys, how="outer", validate="one_to_one", indicator=True)

