import subprocess
import sys
import os

def test_main_output():
    """
    Test that the main script runs without errors and produces expected output.
    """
    # Run the main module as a subprocess
    result = subprocess.run(
        [sys.executable, "-m", "src.main"],
        capture_output=True,
        text=True,
        check=True
    )
    # Ensure the process exited successfully
    assert result.returncode == 0
    # Check that the output contains the greeting and addition result
    assert "Hello, Alice!" in result.stdout
    assert "Adding 5 + 7 = 12" in result.stdout
    assert "The result of the addition is: 12" in result.stdout
