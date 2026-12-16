import shutil

import pandas as pd
import pytest

from scripts.setup_data_workspace import initialize_data_workspace, workspace_status
from src.config import ROOT
from src.data import load_csv, safe_merge


def test_load_csv_detects_cp949(tmp_path):
    path = tmp_path / "kosis.csv"
    path.write_bytes("항목,값\n매출,10\n".encode("cp949"))
    frame = load_csv(path)
    assert frame.iloc[0, 0] == "매출"
    assert frame.iloc[0, 1] == 10


def test_safe_merge_checks_keys_and_cardinality():
    left = pd.DataFrame({"year": [2023, 2024], "sales": [10, 12]})
    right = pd.DataFrame({"year": [2023, 2024], "employees": [5, 6]})
    result = safe_merge(left, right, on="year", validate="one_to_one")
    assert len(result) == 2
    duplicated = pd.DataFrame({"year": [2023, 2023], "employees": [5, 6]})
    with pytest.raises(pd.errors.MergeError):
        safe_merge(left, duplicated, on="year", validate="one_to_one")


def test_workspace_init_creates_only_blank_register_and_folders(tmp_path):
    shutil.copytree(ROOT / "config", tmp_path / "config")
    metadata = tmp_path / "data" / "metadata"
    metadata.mkdir(parents=True)
    shutil.copyfile(
        ROOT / "data" / "metadata" / "dataset_register_template.csv",
        metadata / "dataset_register_template.csv",
    )
    initialize_data_workspace(tmp_path)
    register = metadata / "dataset_register.csv"
    assert register.is_file()
    assert register.read_text(encoding="utf-8").splitlines() == [
        "table_id,table_name,source_url,downloaded_at,period,population,unit,file_path,member,usage_terms,notes"
    ]
    report = workspace_status(tmp_path)
    assert report["metadata_rows"] == 0
    assert report["raw_csvs"] == 0

def test_load_csv_string_mode_preserves_leading_zero_and_literal_na(tmp_path):
    path = tmp_path / "codes.csv"
    path.write_bytes("코드,상태\n00123,NA\n".encode("cp949"))
    frame = load_csv(path, dtype="string", keep_default_na=False)
    assert frame.loc[0, "코드"] == "00123"
    assert frame.loc[0, "상태"] == "NA"
