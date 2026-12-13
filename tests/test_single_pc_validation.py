from pathlib import Path

import pytest

from scripts.simulate_six_member_pc import (
    powershell_batch_command,
    powershell_junction_command,
    reviewer_assignments,
    simulated_identity,
    simulation_branch_name,
    synthetic_member_payload,
    validate_output_path,
    write_report,
)
from src.team import load_team_config


def test_simulation_branches_follow_six_member_prefixes():
    members = load_team_config()["members"]
    assert len(members) == 6
    assert [
        simulation_branch_name(member, index)
        for index, member in enumerate(members, start=1)
    ] == [
        "tasks/member-01/99901-single-pc-validation",
        "tasks/member-02/99902-single-pc-validation",
        "tasks/member-03/99903-single-pc-validation",
        "tasks/member-04/99904-single-pc-validation",
        "tasks/member-05/99905-single-pc-validation",
        "tasks/member-06/99906-single-pc-validation",
    ]


def test_simulated_git_identities_cannot_be_confused_with_real_accounts():
    members = load_team_config()["members"]
    identities = [simulated_identity(member) for member in members]
    assert len({email for _, email in identities}) == 6
    assert all(email.endswith("@single-pc.invalid") for _, email in identities)


def test_peer_review_rotation_has_no_self_review():
    members = load_team_config()["members"]
    assignments = reviewer_assignments(members)
    assert len(assignments) == 6
    assert all(item["author"] != item["reviewer"] for item in assignments)
    assert {item["reviewer"] for item in assignments} == {
        member["id"] for member in members
    }
    assert all(item["human_review"] is False for item in assignments)


def test_simulation_payload_contains_no_real_observations_or_account():
    member = load_team_config()["members"][0]
    payload = synthetic_member_payload(member)
    assert payload["simulation_only"] is True
    assert payload["real_kosis_observations"] == 0
    assert payload["github_account"] is None
    assert payload["member_id"] == "member_01"


def test_output_directory_must_be_outside_repository(tmp_path):
    with pytest.raises(ValueError):
        validate_output_path(Path(__file__).resolve().parents[1] / "local-simulation-output")


def test_output_directory_must_not_overwrite_existing_data(tmp_path):
    existing = tmp_path / "existing"
    existing.mkdir()
    with pytest.raises(FileExistsError):
        validate_output_path(existing)
    new_path = validate_output_path(tmp_path / "new-output")
    assert new_path == (tmp_path / "new-output").resolve()


def test_batch_setup_command_quotes_windows_paths_safely():
    command = powershell_batch_command(
        r"C:\Program Files\sub_study\scripts\setup.bat",
        r"C:\Users\Test User\Python313\python.exe",
    )
    assert command == (
        "& 'C:\\Program Files\\sub_study\\scripts\\setup.bat' "
        "'C:\\Users\\Test User\\Python313\\python.exe'; exit $LASTEXITCODE"
    )


def test_batch_setup_command_escapes_single_quotes():
    command = powershell_batch_command(
        r"C:\Users\O'Brien\setup.bat",
        r"C:\Users\O'Brien\python.exe",
    )
    assert "O''Brien" in command


def test_shared_environment_junction_command_quotes_paths():
    command = powershell_junction_command(
        r"C:\Users\Test User\member_02\.venv",
        r"C:\Users\Test User\shared envs\python313",
    )
    assert "-ItemType Junction" in command
    assert "'C:\\Users\\Test User\\member_02\\.venv'" in command
    assert "'C:\\Users\\Test User\\shared envs\\python313'" in command


def test_report_counts_python_starter_suites_not_notebooks(tmp_path):
    report = {"members": [
        {"member_id": "member_01", "job_function": "test",
         "python_expected": "3.12", "full_ci": "passed"},
        {"member_id": "member_02", "job_function": "test",
         "python_expected": "3.13", "full_ci": "failed"},
    ]}
    write_report(tmp_path, report)
    text = (tmp_path / "report.md").read_text(encoding="utf-8")
    assert "Python starter suites: 1/6 passed" in text
    assert "Notebook executions" not in text
