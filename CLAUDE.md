# Daily Focus

Python CLI tool for setting and tracking daily focus items.

## Project Structure

```
daily-focus/
├── .claude/
│   ├── settings.json    # Allowed commands
│   └── commands/        # Slash commands (/test, /install, etc.)
├── src/daily_focus/
│   ├── __init__.py      # Version
│   ├── cli.py           # Click CLI
│   └── storage.py       # JSON storage, validation, types
├── tests/
│   ├── test_cli.py
│   └── test_storage.py
├── pyproject.toml
├── .gitignore
└── .venv/               # Not in git
```

## Setup

```bash
.venv\Scripts\activate   # Windows
source .venv/bin/activate # Unix
pip install -e ".[dev]"
```

## Commands

```bash
pytest                          # Run tests
pytest --cov=daily_focus        # With coverage
focus set "Task"                # Set focus (validates: non-empty, max 500 chars)
focus show                      # View current
focus done                      # Complete and add to history
focus clear                     # Clear and add to history (marked as not completed)
focus history                   # View history
focus history -n 5              # Limit to 5 items
```

## Key Implementation Details

- Storage: `~/.daily-focus/focus.json`
- Handles corrupted JSON gracefully (returns empty state)
- Input validation via `ValidationError` exception
- Both `done` and `clear` add items to history (with different `completed` status)
- TypedDict for type safety: `FocusItem`, `FocusData`
