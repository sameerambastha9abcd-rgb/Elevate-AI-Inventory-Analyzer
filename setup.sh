#!/bin/bash
# Setup script for the project

echo "=========================================="
echo "Azure Text Analytics Setup"
echo "=========================================="
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi
echo "✓ Dependencies installed"
echo

# Check for .env file
if [ ! -f .env ]; then
    echo "⚠ .env file not found"
    echo "Creating .env from .env.example..."
    cp .env.example .env
    echo "✓ .env file created"
    echo
    echo "⚠ IMPORTANT: Please edit .env and add your Azure credentials:"
    echo "   - AZURE_LANGUAGE_KEY: Your Azure Text Analytics key"
    echo "   - AZURE_ENDPOINT: Your Azure endpoint URL"
    echo
else
    echo "✓ .env file found"
    echo
fi

# Optional: Run tests
echo "Running tests..."
if command -v pytest &> /dev/null; then
    pytest tests/ -v
    if [ $? -ne 0 ]; then
        echo "⚠ Some tests failed, but setup is complete"
    fi
else
    echo "⚠ pytest not installed, skipping tests"
    echo "  Install with: pip install pytest"
fi

echo
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo
echo "To run the demo:"
echo "  python demo_sentiment_analyzer.py"
echo
echo "To run with real Azure credentials:"
echo "  python sentiment_analyzer.py"
echo
