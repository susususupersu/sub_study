"""Result contract: keep incompatible series separate rather than joining blindly."""
import pandas as pd
from src.preprocessing.standardize import KEY, FIELDS, validate_observations

def combine_observations(frames):
    """각 분야에서 검증한 표준 관측값을 행 방향으로 이어 붙입니다.

    서로 다른 통계표를 임의 JOIN하지 않습니다. 모든 입력과 결합 결과의
    관측 키가 유일한지 다시 검사합니다.
    """
    if not frames:
        raise ValueError("At least one validated result required")
    for frame in frames:
        validate_observations(frame)
    # concat(axis=0 기본값)은 같은 열 구조의 결과를 위아래로 쌓습니다.
    out = pd.concat([f[FIELDS] for f in frames], ignore_index=True)
    validate_observations(out)
    return out.sort_values(KEY).reset_index(drop=True)
