import logging
from rich.logging import RichHandler
from rich.console import Console
from rich import print as rprint

from .utils import greet, add

# Configure logging to use RichHandler for colored output
logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler()]
)

logger = logging.getLogger(__name__)

def main() -> None:
    """
    Main entry point for the application.
    """
    console = Console()
    console.print("[bold magenta]Welcome to the Rich Demo Application![/bold magenta]")
    greet("Alice")
    result = add(5, 7)
    logger.info(f"The result of the addition is: {result}")

if __name__ == "__main__":
    main()
