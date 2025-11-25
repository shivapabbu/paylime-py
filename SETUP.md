# Setup Guide

Quick setup guide for the Paylime Testing Framework (Python).

## Initial Setup

1. **Install Python (if not already installed):**
   ```bash
   # Check Python version (should be 3.8+)
   python3 --version
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright browsers:**
   ```bash
   playwright install
   ```

4. **Verify installation:**
   ```bash
   pytest --version
   playwright --version
   ```

## Configuration

1. **Set environment variables (optional):**
   Create a `.env` file in the root directory:
   ```env
   BASE_URL=https://lcs-dev.web.boeing.com
   ENVIRONMENT=development
   HEADLESS=false
   SLOW_MO=500
   ```

2. **Update pytest config (if needed):**
   Edit `pytest.ini` to customize:
   - Test paths
   - Markers
   - Report options

3. **Update conftest.py (if needed):**
   Edit `conftest.py` to customize:
   - Browser launch arguments
   - Base URL
   - Fixtures

## Quick Start

### 🎯 Run Interactive Tests (Selenium-like - See Browser Open!)

1. **Run interactive Boeing LCS tests (visible browser with navigation):**
   ```bash
   pytest tests/test_boeing_lcs_interactive.py --headed
   ```
   This will open the browser visibly and you'll see all navigation happening!

2. **Run Boeing tests with visible browser:**
   ```bash
   pytest tests/test_boeing_india.py --headed
   ```

3. **Run any test with visible browser:**
   ```bash
   pytest --headed
   ```

### Other Test Commands

4. **Run the sample Boeing test (headless):**
   ```bash
   pytest tests/test_boeing_india.py
   ```

5. **Run all tests:**
   ```bash
   pytest
   ```

6. **View test results:**
   ```bash
   pytest --html=test-results/report.html
   open test-results/report.html
   ```

## Next Steps

- Read the main [README.md](./README.md) for detailed documentation
- Check [tests/README.md](./tests/README.md) for test writing guidelines
- Review [utils/README.md](./utils/README.md) for utility functions

## Troubleshooting

### Python not found
```bash
# Install Python 3.8+ from python.org or use package manager
# macOS: brew install python3
# Linux: sudo apt-get install python3
```

### Dependencies not installing
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Browsers not installed
```bash
playwright install
```

### Permission issues (Linux)
```bash
playwright install-deps
```

### Virtual Environment (Recommended)
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```
