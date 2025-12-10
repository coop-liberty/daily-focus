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
    with patch.object(storage, "get_data_dir", return_value=tmp_path):
        yield tmp_path


class TestSetCommand:
    def test_set_focus(self, runner, temp_data_dir):
        result = runner.invoke(main, ["set", "My focus"])
        assert result.exit_code == 0
        assert "Focus set: My focus" in result.output

    def test_set_empty_focus_fails(self, runner, temp_data_dir):
        result = runner.invoke(main, ["set", ""])
        assert result.exit_code == 1
        assert "cannot be empty" in result.output

    def test_set_whitespace_focus_fails(self, runner, temp_data_dir):
        result = runner.invoke(main, ["set", "   "])
        assert result.exit_code == 1
        assert "cannot be empty" in result.output


class TestShowCommand:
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


class TestDoneCommand:
    def test_done(self, runner, temp_data_dir):
        runner.invoke(main, ["set", "Finish this"])
        result = runner.invoke(main, ["done"])

        assert result.exit_code == 0
        assert "Completed: Finish this" in result.output

    def test_done_no_focus(self, runner, temp_data_dir):
        result = runner.invoke(main, ["done"])
        assert result.exit_code == 0
        assert "No focus to complete" in result.output


class TestClearCommand:
    def test_clear(self, runner, temp_data_dir):
        runner.invoke(main, ["set", "Clear this"])
        result = runner.invoke(main, ["clear"])

        assert result.exit_code == 0
        assert "Cleared: Clear this" in result.output

    def test_clear_no_focus(self, runner, temp_data_dir):
        result = runner.invoke(main, ["clear"])
        assert result.exit_code == 0
        assert "No focus to clear" in result.output


class TestHistoryCommand:
    def test_history_shows_completed(self, runner, temp_data_dir):
        runner.invoke(main, ["set", "First task"])
        runner.invoke(main, ["done"])

        result = runner.invoke(main, ["history"])
        assert result.exit_code == 0
        assert "First task" in result.output
        assert "DONE" in result.output

    def test_history_shows_cleared(self, runner, temp_data_dir):
        runner.invoke(main, ["set", "Cleared task"])
        runner.invoke(main, ["clear"])

        result = runner.invoke(main, ["history"])
        assert result.exit_code == 0
        assert "Cleared task" in result.output
        assert "CLEARED" in result.output

    def test_history_empty(self, runner, temp_data_dir):
        result = runner.invoke(main, ["history"])
        assert result.exit_code == 0
        assert "No history yet" in result.output

    def test_history_limit(self, runner, temp_data_dir):
        for i in range(5):
            runner.invoke(main, ["set", f"Task {i}"])
            runner.invoke(main, ["done"])

        result = runner.invoke(main, ["history", "-n", "2"])
        assert result.exit_code == 0
        assert "Task 3" in result.output
        assert "Task 4" in result.output
        assert "Task 0" not in result.output


class TestVersionCommand:
    def test_version(self, runner):
        result = runner.invoke(main, ["--version"])
        assert result.exit_code == 0
        assert "0.1.0" in result.output
