"""Result contract: keep incompatible series separate rather than joining blindly."""
import pandas as pd
from src.preprocessing.standardize import KEY, FIELDS, validate_observations

def combine_observations(frames):
    if not frames:
        raise ValueError("At least one validated result required")
    for frame in frames:
        validate_observations(frame)
    out = pd.concat([f[FIELDS] for f in frames], ignore_index=True)
    validate_observations(out)
    return out.sort_values(KEY).reset_index(drop=True)
