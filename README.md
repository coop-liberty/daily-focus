# Daily Focus

A simple CLI tool to set and track your daily focus.

## Installation

```bash
# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"
```

## Usage

```bash
# Set your focus for today
focus set "Complete the API integration"

# View your current focus
focus show

# Mark focus as complete
focus done

# Clear your focus
focus clear

# View history
focus history
```

## Development

```bash
# Run tests
pytest

# Run tests with coverage
pytest --cov=daily_focus
```
