import hashlib
from pathlib import Path

def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def checked_merge(left, right, keys, approved=False):
    if not approved:
        raise ValueError("Check merge_registry and statistical compatibility first")
    for frame in (left, right):
        if frame[keys].isna().any().any() or frame.duplicated(keys).any():
            raise ValueError("Missing or duplicate join key")
    return left.merge(right, on=keys, how="outer", validate="one_to_one", indicator=True)

