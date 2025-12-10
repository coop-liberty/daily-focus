# Daily Focus - Claude Code Project Guide

This is a simple Python CLI tool for setting and tracking daily focus items.

## Project Structure

```
daily-focus/
├── src/daily_focus/     # Main source code
│   ├── __init__.py      # Package init with version
│   ├── cli.py           # Click CLI commands
│   └── storage.py       # JSON file storage layer
├── tests/               # Pytest test suite
├── pyproject.toml       # Project configuration
└── .venv/               # Virtual environment (not in git)
```

## Development Setup

```bash
# Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Unix

# Install in dev mode
pip install -e ".[dev]"
```

## Common Tasks

### Running tests
```bash
pytest
pytest --cov=daily_focus  # with coverage
```

### Using the CLI
```bash
focus set "My task"   # Set focus
focus show            # View current
focus done            # Mark complete
focus clear           # Clear without completing
focus history         # View past focuses
```

## Architecture Notes

- **Storage**: Uses JSON file at `~/.daily-focus/focus.json`
- **CLI**: Built with Click for clean command structure
- **No database**: Intentionally simple, file-based storage

## Code Conventions

- Use type hints for function signatures
- Keep functions small and focused
- Tests use pytest fixtures with `tmp_path` for isolation
