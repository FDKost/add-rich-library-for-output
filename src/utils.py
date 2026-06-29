from rich.console import Console
from rich import print as rprint

console = Console()

def greet(name: str) -> None:
    """
    Greet a user with a styled message using Rich.
    """
    console.print(f"[bold cyan]Hello, [underline]{name}[/underline]![/bold cyan]")

def add(a: int, b: int) -> int:
    """
    Return the sum of two integers.
    """
    result = a + b
    console.print(f"[green]Adding[/green] [bold]{a}[/bold] + [bold]{b}[/bold] = [bold]{result}[/bold]")
    return result
