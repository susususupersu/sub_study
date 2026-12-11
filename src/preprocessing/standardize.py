"""Explicitly mapped flat CSV only; KOSIS multi-header layouts require a reviewed adapter."""
from decimal import Decimal, InvalidOperation
import re
import pandas as pd

KEY = ["table_id", "year", "population_code", "classification_version", "grain",
       "dimension_key", "metric_code", "unit"]
FIELDS = KEY + ["value", "missing_reason"]

def standardize(frame, mapping, constants, missing_codes):
    """원본 열을 명시적 매핑에 따라 표준 관측 스키마로 변환합니다.

    mapping은 원본 열 이름, constants는 표 전체에 적용할 확인된 메타정보,
    missing_codes는 원본 결측 기호와 사유의 대응표입니다.
    """
    if set(mapping) & set(constants):
        raise ValueError("A field cannot be mapped and constant")
    if set(mapping) | set(constants) != set(KEY + ["value"]):
        raise ValueError("Map or supply each required field explicitly")
    if "value" not in mapping or "year" not in mapping:
        raise ValueError("Year and value must come from source columns")
    if not set(mapping.values()) <= set(frame.columns):
        raise ValueError("Mapped source columns absent")
    if frame.empty:
        raise ValueError("Empty source")
    out = pd.DataFrame(index=frame.index)
    for field in KEY + ["value"]:
        if field in mapping:
            out[field] = frame[mapping[field]].astype("string").str.strip()
        else:
            if constants[field] is None:
                raise ValueError("Null metadata constant")
            out[field] = str(constants[field]).strip()
    for field in KEY:
        if out[field].isna().any() or out[field].eq("").any():
            raise ValueError(f"Blank key: {field}")
    if not out["year"].str.fullmatch(r"[0-9]{4}").all():
        raise ValueError("Year must be a four-digit annual observation")
    out["year"] = out["year"].astype(int)
    if not out["year"].between(2015, 2100).all():
        raise ValueError("Year outside configured project scope")
    # 숫자 변환은 쉼표가 포함된 정수/소수만 허용합니다. 임의 문자를 추측 변환하지 않습니다.
    def parse(raw):
        if pd.isna(raw):
            raw = ""
        if raw in missing_codes:
            reason = missing_codes[raw]
            if not isinstance(reason, str) or not reason.strip():
                raise ValueError("Missing value requires documented reason")
            return None, reason
        if not re.fullmatch(r"[+-]?(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\.[0-9]+)?", raw):
            raise ValueError("Unexpected numeric token; review source-specific rules")
        try:
            return Decimal(raw.replace(",", "")), None
        except InvalidOperation:
            raise ValueError("Invalid numeric token") from None
    pairs = [parse(v) for v in out["value"]]
    out["value"] = [v for v, _ in pairs]
    out["missing_reason"] = [r for _, r in pairs]
    validate_observations(out)
    return out[FIELDS].reset_index(drop=True)

def validate_observations(frame):
    """필수 열·관측 키 유일성·숫자값·결측 사유의 일관성을 검사합니다."""
    if set(FIELDS) - set(frame.columns):
        raise ValueError("Required fields absent")
    if frame.empty or frame[KEY].isna().any().any() or frame.duplicated(KEY).any():
        raise ValueError("Empty data, null key or duplicate observation")
    if frame[KEY].astype("string").apply(lambda x: x.str.strip().eq("")).any().any():
        raise ValueError("Blank observation key")
    # 값이 비어 있으면 결측 사유가 반드시 있어야 하며, 숫자값과 결측 사유는 공존할 수 없습니다.
    missing = frame["value"].isna()
    reason = frame["missing_reason"].astype("string").fillna("").str.strip().ne("")
    if not missing.eq(reason).all():
        raise ValueError("A missing value needs a reason; a number cannot have a missing reason")
    for value in frame.loc[~missing, "value"]:
        try:
            if not Decimal(str(value)).is_finite():
                raise ValueError("Non-finite value")
        except InvalidOperation:
            raise ValueError("Invalid numeric value") from None
