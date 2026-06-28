#!/usr/bin/env python3
"""
Entry point for the application.
"""

import sys
from backend import greet, show_items

def main() -> None:
    """
    Main function that greets the user and displays a sample table of items.
    """
    # Get name from command line arguments or default to "World"
    name = sys.argv[1] if len(sys.argv) > 1 else "World"

    # Greet the user
    greet(name)

    # Sample data to display in a table
    items = ["apple", "banana", "cherry"]
    show_items(items)

if __name__ == "__main__":
    main()
