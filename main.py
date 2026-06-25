from rich.console import Console
from rich.table import Table
from rich.panel import Panel

# Instantiate a global console object
console = Console()

def main():
    console.print("[bold green]Welcome to the Rich Demo![/bold green]")

    # Create a table
    table = Table(title="Sample Data")

    table.add_column("ID", style="cyan", no_wrap=True)
    table.add_column("Name", style="magenta")
    table.add_column("Score", justify="right", style="yellow")

    data = [
        ("1", "Alice", "95"),
        ("2", "Bob", "88"),
        ("3", "Charlie", "92"),
    ]

    for row in data:
        table.add_row(*row)

    console.print(table)

    console.print(Panel("This is a panel with some information.", title="Info Panel", subtitle="Rich Library"))

if __name__ == "__main__":
    main()
