"""Tests for the CLI module."""

from unittest.mock import patch

import pytest
from click.testing import CliRunner

from daily_focus import storage
from daily_focus.cli import main


@pytest.fixture
def runner():
    return CliRunner()


@pytest.fixture
def temp_data_dir(tmp_path):
    """Use a temporary directory for data storage."""
    with patch.object(storage, "get_data_dir", return_value=tmp_path):
        yield tmp_path


class TestCLI:
    def test_set_focus(self, runner, temp_data_dir):
        result = runner.invoke(main, ["set", "My focus"])
        assert result.exit_code == 0
        assert "Focus set: My focus" in result.output

    def test_show_focus(self, runner, temp_data_dir):
        runner.invoke(main, ["set", "Test focus"])
        result = runner.invoke(main, ["show"])

        assert result.exit_code == 0
        assert "Test focus" in result.output
        assert "IN PROGRESS" in result.output

    def test_show_no_focus(self, runner, temp_data_dir):
        result = runner.invoke(main, ["show"])
        assert result.exit_code == 0
        assert "No focus set" in result.output

    def test_done(self, runner, temp_data_dir):
        runner.invoke(main, ["set", "Finish this"])
        result = runner.invoke(main, ["done"])

        assert result.exit_code == 0
        assert "Completed: Finish this" in result.output

    def test_done_no_focus(self, runner, temp_data_dir):
        result = runner.invoke(main, ["done"])
        assert result.exit_code == 0
        assert "No focus to complete" in result.output

    def test_clear(self, runner, temp_data_dir):
        runner.invoke(main, ["set", "Clear this"])
        result = runner.invoke(main, ["clear"])

        assert result.exit_code == 0
        assert "Cleared: Clear this" in result.output

    def test_history(self, runner, temp_data_dir):
        runner.invoke(main, ["set", "First task"])
        runner.invoke(main, ["done"])
        runner.invoke(main, ["set", "Second task"])
        runner.invoke(main, ["done"])

        result = runner.invoke(main, ["history"])
        assert result.exit_code == 0
        assert "First task" in result.output
        assert "Second task" in result.output

    def test_history_empty(self, runner, temp_data_dir):
        result = runner.invoke(main, ["history"])
        assert result.exit_code == 0
        assert "No history yet" in result.output

    def test_version(self, runner):
        result = runner.invoke(main, ["--version"])
        assert result.exit_code == 0
        assert "0.1.0" in result.output
