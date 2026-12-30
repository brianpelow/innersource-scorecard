"""The command scores what it was asked to score, or nothing."""

from __future__ import annotations

import json
import subprocess

from typer.testing import CliRunner

from scorecard import cli
from scorecard.checks.adoption import _check_recent_activity


def test_missing_folder_is_an_error() -> None:
    result = CliRunner().invoke(cli.app, ["score", "./does-not-exist"])
    assert result.exit_code == 1


def test_failed_clone_scores_nothing(monkeypatch) -> None:
    failed = subprocess.CompletedProcess([], 128, "", "not found")
    monkeypatch.setattr(cli.subprocess, "run", lambda *a, **k: failed)
    result = CliRunner().invoke(cli.app, ["score", "owner/missing"])
    assert result.exit_code == 1
    assert "Nothing was scored" in result.output


def test_local_folder_is_scored_under_its_own_name(tmp_path) -> None:
    repo = tmp_path / "svc"
    repo.mkdir()
    result = CliRunner().invoke(cli.app, ["score", str(repo), "--json"])
    assert json.loads(result.output)["repo"] == "svc"


def test_activity_needs_a_commit(tmp_path) -> None:
    assert _check_recent_activity(tmp_path) is False
