"""
Backend module that uses Rich for formatted console output.
"""

from rich.console import Console
from rich.table import Table
from rich import traceback

# Enable Rich traceback for better error visibility
traceback.install(show_locals=True)

# Create a global console instance
console = Console()

def greet(name: str) -> None:
    """
    Print a greeting message in bold green text.

    Args:
        name: The name of the person to greet.
    """
    console.print(f"[bold green]Hello, {name}![/bold green]")

def show_items(items: list) -> None:
    """
    Display a list of items in a Rich table.

    Args:
        items: A list of items to display.
    """
    table = Table(title="Items")
    table.add_column("Index", style="cyan", no_wrap=True)
    table.add_column("Item", style="magenta")

    for idx, item in enumerate(items, start=1):
        table.add_row(str(idx), str(item))

    console.print(table)

def log_error(message: str) -> None:
    """
    Log an error message using Rich's console.log with red styling.

    Args:
        message: The error message to log.
    """
    console.log(f"[bold red]ERROR:[/bold red] {message}")
