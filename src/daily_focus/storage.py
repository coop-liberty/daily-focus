"""Storage module for persisting focus data."""

import json
from datetime import date
from pathlib import Path
from typing import TypedDict


class FocusItem(TypedDict):
    text: str
    date: str
    completed: bool


class FocusData(TypedDict):
    current: FocusItem | None
    history: list[FocusItem]


MAX_FOCUS_LENGTH = 500


class ValidationError(Exception):
    pass


def get_data_dir() -> Path:
    data_dir = Path.home() / ".daily-focus"
    data_dir.mkdir(exist_ok=True)
    return data_dir


def get_data_file() -> Path:
    return get_data_dir() / "focus.json"


def load_data() -> FocusData:
    data_file = get_data_file()
    if not data_file.exists():
        return {"current": None, "history": []}

    try:
        with open(data_file, "r") as f:
            data = json.load(f)
            if not isinstance(data, dict):
                return {"current": None, "history": []}
            return data
    except (json.JSONDecodeError, OSError):
        return {"current": None, "history": []}


def save_data(data: FocusData) -> None:
    with open(get_data_file(), "w") as f:
        json.dump(data, f, indent=2)


def validate_focus_text(text: str) -> str:
    text = text.strip()
    if not text:
        raise ValidationError("Focus text cannot be empty")
    if len(text) > MAX_FOCUS_LENGTH:
        raise ValidationError(f"Focus text cannot exceed {MAX_FOCUS_LENGTH} characters")
    return text


def set_focus(text: str) -> None:
    text = validate_focus_text(text)
    data = load_data()
    data["current"] = {
        "text": text,
        "date": date.today().isoformat(),
        "completed": False,
    }
    save_data(data)


def get_focus() -> FocusItem | None:
    data = load_data()
    return data.get("current")


def complete_focus() -> FocusItem | None:
    data = load_data()
    current = data.get("current")

    if current is None:
        return None

    current["completed"] = True
    data["history"].append(current)
    data["current"] = None
    save_data(data)
    return current


def clear_focus() -> FocusItem | None:
    data = load_data()
    current = data.get("current")

    if current is None:
        return None

    current["completed"] = False
    data["history"].append(current)
    data["current"] = None
    save_data(data)
    return current


def get_history() -> list[FocusItem]:
    data = load_data()
    return data.get("history", [])
