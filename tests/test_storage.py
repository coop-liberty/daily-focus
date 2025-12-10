"""Tests for the storage module."""

import json
from datetime import date
from unittest.mock import patch

import pytest

from daily_focus import storage


@pytest.fixture
def temp_data_dir(tmp_path):
    """Use a temporary directory for data storage."""
    with patch.object(storage, "get_data_dir", return_value=tmp_path):
        yield tmp_path


class TestStorage:
    def test_set_and_get_focus(self, temp_data_dir):
        storage.set_focus("Test focus")
        focus = storage.get_focus()

        assert focus is not None
        assert focus["text"] == "Test focus"
        assert focus["date"] == date.today().isoformat()
        assert focus["completed"] is False

    def test_get_focus_when_none(self, temp_data_dir):
        focus = storage.get_focus()
        assert focus is None

    def test_complete_focus(self, temp_data_dir):
        storage.set_focus("Complete me")
        completed = storage.complete_focus()

        assert completed is not None
        assert completed["text"] == "Complete me"
        assert completed["completed"] is True
        assert storage.get_focus() is None

    def test_complete_focus_when_none(self, temp_data_dir):
        result = storage.complete_focus()
        assert result is None

    def test_clear_focus(self, temp_data_dir):
        storage.set_focus("Clear me")
        cleared = storage.clear_focus()

        assert cleared is not None
        assert cleared["text"] == "Clear me"
        assert storage.get_focus() is None

    def test_clear_focus_when_none(self, temp_data_dir):
        result = storage.clear_focus()
        assert result is None

    def test_history(self, temp_data_dir):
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
