"""CLI smoke tests."""

from __future__ import annotations

from pathlib import Path

import pytest

from coursework_cv.presentation.cli import (
    EXIT_CONFIG_ERROR,
    EXIT_NOT_IMPLEMENTED,
    EXIT_OK,
    FUTURE_COMMANDS,
    main,
)

COURSEWORK_ROOT = Path(__file__).resolve().parents[2]


def test_help_exits_ok(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["--help"])
    assert excinfo.value.code == EXIT_OK
    assert "coursework-cv" in capsys.readouterr().out


def test_no_command_prints_help(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == EXIT_OK
    assert "status" in capsys.readouterr().out


def test_status_exits_ok(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--root", str(COURSEWORK_ROOT), "status"]) == EXIT_OK
    out = capsys.readouterr().out
    assert "execution_mode: read_only" in out
    assert "pending_owner_decisions:" in out
    assert str(COURSEWORK_ROOT.resolve()) in out


def test_status_json(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--root", str(COURSEWORK_ROOT), "--json", "status"]) == EXIT_OK
    assert '"execution_mode": "read_only"' in capsys.readouterr().out


def test_config_command_exits_ok(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--root", str(COURSEWORK_ROOT), "config"]) == EXIT_OK
    assert "config_sha256" in capsys.readouterr().out


def test_missing_configuration_is_error(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--root", str(tmp_path), "status"]) == EXIT_CONFIG_ERROR
    assert "error:" in capsys.readouterr().out


def test_invalid_argument_is_usage_error() -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["--not-a-flag"])
    assert excinfo.value.code != 0


@pytest.mark.parametrize("command", sorted(FUTURE_COMMANDS))
def test_future_commands_do_not_fake_success(command: str, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--root", str(COURSEWORK_ROOT), command]) == EXIT_NOT_IMPLEMENTED
    assert "NOT_IMPLEMENTED" in capsys.readouterr().out


def test_future_command_reports_work_package(capsys: pytest.CaptureFixture[str]) -> None:
    main(["--root", str(COURSEWORK_ROOT), "silver"])
    assert "WP05" in capsys.readouterr().out


def test_bronze_command_requires_approval(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--root", str(COURSEWORK_ROOT), "audit", "--dataset", "kitti", "--execute"]) == 4
    assert "BLOCKED" in capsys.readouterr().out


def test_verify_split_runs_read_only(capsys: pytest.CaptureFixture[str]) -> None:
    # 0 when every dataset is verified, 4 while a dataset is still missing.
    assert main(["--root", str(COURSEWORK_ROOT), "verify-split"]) in {0, 4}
    assert "requires --execute" not in capsys.readouterr().out
