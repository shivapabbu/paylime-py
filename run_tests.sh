#!/bin/bash

# Paylime Testing Framework - Test Runner Script
# This script helps you run tests easily

echo "🚀 Paylime Testing Framework - Test Runner"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if dependencies are installed
if ! python3 -c "import pytest" 2>/dev/null; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
    echo "📦 Installing Playwright browsers..."
    playwright install
fi

# Parse command line arguments
if [ "$1" == "interactive" ] || [ "$1" == "i" ]; then
    echo "🌐 Running interactive tests (visible browser)..."
    pytest tests/test_boeing_lcs_interactive.py --headed
elif [ "$1" == "boeing" ] || [ "$1" == "b" ]; then
    echo "🌐 Running Boeing tests (visible browser)..."
    pytest tests/test_boeing_india.py --headed
elif [ "$1" == "all" ] || [ "$1" == "a" ]; then
    echo "🌐 Running all tests (visible browser)..."
    pytest --headed
elif [ "$1" == "headless" ] || [ "$1" == "h" ]; then
    echo "🌐 Running all tests (headless)..."
    HEADLESS=true pytest
else
    echo "Usage: ./run_tests.sh [option]"
    echo ""
    echo "Options:"
    echo "  interactive, i  - Run interactive tests with visible browser"
    echo "  boeing, b       - Run Boeing tests with visible browser"
    echo "  all, a          - Run all tests with visible browser"
    echo "  headless, h     - Run all tests in headless mode"
    echo ""
    echo "Example: ./run_tests.sh interactive"
fi

