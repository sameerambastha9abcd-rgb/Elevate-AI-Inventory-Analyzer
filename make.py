"""
Makefile-like commands for common tasks.
Usage: python make.py <command>

Available commands:
  install    - Install dependencies
  demo       - Run demo sentiment analyzer
  run        - Run sentiment analyzer with Azure credentials
  test       - Run unit tests
  clean      - Clean up generated files
"""
import subprocess
import sys
from pathlib import Path
import shutil


def install():
    """Install project dependencies."""
    print("Installing dependencies...")
    result = subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    if result.returncode == 0:
        print("✓ Dependencies installed successfully")
    return result.returncode


def demo():
    """Run demo sentiment analyzer."""
    print("Running demo sentiment analyzer...")
    result = subprocess.run([sys.executable, "demo_sentiment_analyzer.py"])
    return result.returncode


def run():
    """Run sentiment analyzer with real Azure credentials."""
    print("Running sentiment analyzer with Azure credentials...")
    result = subprocess.run([sys.executable, "sentiment_analyzer.py"])
    return result.returncode


def test():
    """Run unit tests."""
    print("Running unit tests...")
    result = subprocess.run([sys.executable, "-m", "pytest", "tests/", "-v"])
    if result.returncode == 0:
        print("✓ All tests passed")
    return result.returncode


def clean():
    """Clean up generated files and caches."""
    print("Cleaning up generated files...")
    
    directories_to_remove = [
        "__pycache__",
        ".pytest_cache",
        ".coverage",
        "dist",
        "build",
        "*.egg-info"
    ]
    
    for pattern in directories_to_remove:
        for item in Path(".").rglob(pattern):
            if item.is_dir():
                shutil.rmtree(item)
                print(f"  Removed: {item}")
    
    print("✓ Cleanup complete")
    return 0


def help_command():
    """Display help message."""
    print(__doc__)
    return 0


COMMANDS = {
    "install": install,
    "demo": demo,
    "run": run,
    "test": test,
    "clean": clean,
    "help": help_command,
}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        help_command()
        sys.exit(0)
    
    command = sys.argv[1].lower()
    
    if command not in COMMANDS:
        print(f"Unknown command: {command}")
        help_command()
        sys.exit(1)
    
    result = COMMANDS[command]()
    sys.exit(result)
