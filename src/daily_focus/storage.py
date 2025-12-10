"""Storage module for persisting focus data."""

import json
from datetime import date
from pathlib import Path
from typing import Optional


def get_data_dir() -> Path:
    """Get the data directory, creating it if needed."""
    data_dir = Path.home() / ".daily-focus"
    data_dir.mkdir(exist_ok=True)
    return data_dir


def get_data_file() -> Path:
    """Get the path to the data file."""
    return get_data_dir() / "focus.json"


def load_data() -> dict:
    """Load data from the JSON file."""
    data_file = get_data_file()
    if not data_file.exists():
        return {"current": None, "history": []}

    with open(data_file, "r") as f:
        return json.load(f)


def save_data(data: dict) -> None:
    """Save data to the JSON file."""
    with open(get_data_file(), "w") as f:
        json.dump(data, f, indent=2)


def set_focus(text: str) -> None:
    """Set the current focus."""
    data = load_data()
    data["current"] = {
        "text": text,
        "date": date.today().isoformat(),
        "completed": False,
    }
    save_data(data)


def get_focus() -> Optional[dict]:
    """Get the current focus."""
    data = load_data()
    return data.get("current")


def complete_focus() -> Optional[dict]:
    """Mark the current focus as complete and archive it."""
    data = load_data()
    current = data.get("current")

    if current is None:
        return None

    current["completed"] = True
    data["history"].append(current)
    data["current"] = None
    save_data(data)
    return current


def clear_focus() -> Optional[dict]:
    """Clear the current focus without completing it."""
    data = load_data()
    current = data.get("current")
    data["current"] = None
    save_data(data)
    return current


def get_history() -> list:
    """Get the focus history."""
    data = load_data()
    return data.get("history", [])
