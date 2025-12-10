"""CLI interface for Daily Focus."""

import click

from daily_focus import storage


@click.group()
@click.version_option()
def main():
    """Daily Focus - Set and track your daily focus."""
    pass


@main.command()
@click.argument("text")
def set(text: str):
    """Set your focus for today."""
    storage.set_focus(text)
    click.echo(f"Focus set: {text}")


@main.command()
def show():
    """Show your current focus."""
    focus = storage.get_focus()
    if focus is None:
        click.echo("No focus set. Use 'focus set <text>' to set one.")
        return

    status = "DONE" if focus["completed"] else "IN PROGRESS"
    click.echo(f"[{status}] {focus['text']}")
    click.echo(f"Set on: {focus['date']}")


@main.command()
def done():
    """Mark your current focus as complete."""
    focus = storage.complete_focus()
    if focus is None:
        click.echo("No focus to complete.")
        return

    click.echo(f"Completed: {focus['text']}")


@main.command()
def clear():
    """Clear your current focus without completing it."""
    focus = storage.clear_focus()
    if focus is None:
        click.echo("No focus to clear.")
        return

    click.echo(f"Cleared: {focus['text']}")


@main.command()
@click.option("--limit", "-n", default=10, help="Number of items to show")
def history(limit: int):
    """View your focus history."""
    items = storage.get_history()

    if not items:
        click.echo("No history yet.")
        return

    click.echo(f"Last {min(limit, len(items))} completed focuses:\n")
    for item in reversed(items[-limit:]):
        status = "DONE" if item["completed"] else "CLEARED"
        click.echo(f"  [{item['date']}] [{status}] {item['text']}")


if __name__ == "__main__":
    main()
