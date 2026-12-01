"""Tests for CLI options, validation, and version reporting."""

from __future__ import annotations

from typer.testing import CliRunner

from sloth_tidy import __version__, cli


def test_cli_version_flag() -> None:
    """Verify --version prints package version and exits cleanly."""
    runner = CliRunner()
    result = runner.invoke(cli.app, ["--version"])
    assert result.exit_code == 0
    assert __version__ in result.stdout


def test_cli_history_and_undo_validate_positive_bounds() -> None:
    """Verify non-positive limit/count values are rejected by CLI option bounds."""
    runner = CliRunner()
    history_res = runner.invoke(cli.app, ["history", "--limit", "0"])
    undo_res = runner.invoke(cli.app, ["undo", "0"])
    assert history_res.exit_code != 0
    assert undo_res.exit_code != 0
