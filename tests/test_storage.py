"""Tests for the storage module."""

from datetime import date
from unittest.mock import patch

import pytest

from daily_focus import storage
from daily_focus.storage import ValidationError


@pytest.fixture
def temp_data_dir(tmp_path):
    with patch.object(storage, "get_data_dir", return_value=tmp_path):
        yield tmp_path


class TestSetFocus:
    def test_set_and_get_focus(self, temp_data_dir):
        storage.set_focus("Test focus")
        focus = storage.get_focus()

        assert focus is not None
        assert focus["text"] == "Test focus"
        assert focus["date"] == date.today().isoformat()
        assert focus["completed"] is False

    def test_set_focus_strips_whitespace(self, temp_data_dir):
        storage.set_focus("  padded text  ")
        focus = storage.get_focus()
        assert focus["text"] == "padded text"

    def test_set_focus_empty_raises(self, temp_data_dir):
        with pytest.raises(ValidationError, match="cannot be empty"):
            storage.set_focus("")

    def test_set_focus_whitespace_only_raises(self, temp_data_dir):
        with pytest.raises(ValidationError, match="cannot be empty"):
            storage.set_focus("   ")

    def test_set_focus_too_long_raises(self, temp_data_dir):
        long_text = "x" * 501
        with pytest.raises(ValidationError, match="cannot exceed"):
            storage.set_focus(long_text)

    def test_set_focus_at_max_length_succeeds(self, temp_data_dir):
        max_text = "x" * 500
        storage.set_focus(max_text)
        assert storage.get_focus()["text"] == max_text


class TestGetFocus:
    def test_get_focus_when_none(self, temp_data_dir):
        focus = storage.get_focus()
        assert focus is None


class TestCompleteFocus:
    def test_complete_focus(self, temp_data_dir):
        storage.set_focus("Complete me")
        completed = storage.complete_focus()

        assert completed is not None
        assert completed["text"] == "Complete me"
        assert completed["completed"] is True
        assert storage.get_focus() is None

    def test_complete_focus_adds_to_history(self, temp_data_dir):
        storage.set_focus("Complete me")
        storage.complete_focus()

        history = storage.get_history()
        assert len(history) == 1
        assert history[0]["text"] == "Complete me"
        assert history[0]["completed"] is True

    def test_complete_focus_when_none(self, temp_data_dir):
        result = storage.complete_focus()
        assert result is None


class TestClearFocus:
    def test_clear_focus(self, temp_data_dir):
        storage.set_focus("Clear me")
        cleared = storage.clear_focus()

        assert cleared is not None
        assert cleared["text"] == "Clear me"
        assert storage.get_focus() is None

    def test_clear_focus_adds_to_history(self, temp_data_dir):
        storage.set_focus("Clear me")
        storage.clear_focus()

        history = storage.get_history()
        assert len(history) == 1
        assert history[0]["text"] == "Clear me"
        assert history[0]["completed"] is False

    def test_clear_focus_when_none(self, temp_data_dir):
        result = storage.clear_focus()
        assert result is None


class TestHistory:
    def test_history_order(self, temp_data_dir):
        storage.set_focus("First")
        storage.complete_focus()

        storage.set_focus("Second")
        storage.complete_focus()

        history = storage.get_history()
        assert len(history) == 2
        assert history[0]["text"] == "First"
        assert history[1]["text"] == "Second"

    def test_history_empty(self, temp_data_dir):
        history = storage.get_history()
        assert history == []

    def test_history_includes_cleared_and_completed(self, temp_data_dir):
        storage.set_focus("Completed")
        storage.complete_focus()

        storage.set_focus("Cleared")
        storage.clear_focus()

        history = storage.get_history()
        assert len(history) == 2
        assert history[0]["completed"] is True
        assert history[1]["completed"] is False


class TestErrorHandling:
    def test_load_corrupted_json(self, temp_data_dir):
        data_file = temp_data_dir / "focus.json"
        data_file.write_text("not valid json {{{")

        focus = storage.get_focus()
        assert focus is None

    def test_load_non_dict_json(self, temp_data_dir):
        data_file = temp_data_dir / "focus.json"
        data_file.write_text('["array", "not", "dict"]')

        focus = storage.get_focus()
        assert focus is None
