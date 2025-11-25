# Paylime Testing Framework

A modern, well-organized browser automation testing framework built with **Python**, **pytest**, and **Playwright**. This framework provides a clean structure for writing, organizing, and executing browser-based tests.

## 🚀 Features

- **Python-based**: Built with Python and pytest for easy test development
- **Modern Browser Automation**: Built on Playwright for fast and reliable browser testing
- **Clean Organization**: Well-structured project layout following industry best practices
- **Multiple Browser Support**: Test across Chromium, Firefox, and WebKit
- **Selenium-like Experience**: Visible browser by default so you can see all navigation
- **Comprehensive Reporting**: HTML reports, screenshots, and video recordings
- **Reusable Utilities**: Helper functions and utilities for common operations

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## 🛠️ Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Install Playwright browsers:**
   ```bash
   playwright install
   ```

3. **Verify installation:**
   ```bash
   pytest --version
   playwright --version
   ```

## 📁 Project Structure

```
paylime-test/
├── tests/                          # Test files
│   ├── test_boeing_lcs_interactive.py  # Interactive Boeing LCS tests (sample)
│   ├── test_boeing_india.py        # Boeing LCS Dev website tests
│   ├── test_browser_navigation.py # Browser navigation tests
│   └── test_example.py            # Example test suite
├── utils/                          # Utility functions and helpers
│   ├── browser_helper.py          # Browser operation utilities
│   └── test_config.py             # Test configuration
├── conftest.py                     # Pytest configuration and fixtures
├── pytest.ini                     # Pytest settings
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## 🧪 Running Tests

### Run Interactive Tests (Selenium-like - Visible Browser) ⭐
**This is what you want!** Opens browser visibly so you can see all navigation:

```bash
# Run interactive Boeing LCS tests with visible browser
pytest tests/test_boeing_lcs_interactive.py --headed

# Or run all Boeing tests with visible browser
pytest tests/test_boeing_india.py --headed

# Run all tests with visible browser
pytest --headed
```

### Run all tests (visible browser by default)
```bash
pytest
# Or explicitly with visible browser
pytest --headed
```

### Run tests in headless mode (no visible browser)
```bash
HEADLESS=true pytest
```

### Run specific test file
```bash
pytest tests/test_example.py
```

### Run specific test
```bash
pytest tests/test_boeing_lcs_interactive.py::TestBoeingLCSInteractive::test_open_browser_and_navigate_to_boeing_lcs_dev_website
```

### Run tests for specific browser
```bash
pytest --browser chromium
pytest --browser firefox
pytest --browser webkit
```

### Run with HTML report
```bash
pytest --html=test-results/report.html
```

## 📝 Writing Tests

### Sample Test - Boeing LCS Dev Website

The framework includes a sample test for the Boeing LCS Dev website (`https://lcs-dev.web.boeing.com/`):

```python
import pytest
from playwright.sync_api import Page
from utils.browser_helper import BrowserHelper

class TestBoeingLCS:
    BOEING_URL = "https://lcs-dev.web.boeing.com/"
    
    def test_open_website(self, page: Page):
        browser_helper = BrowserHelper(page)
        browser_helper.navigate_to_url(self.BOEING_URL)
        browser_helper.wait_for_page_load()
        
        assert "lcs-dev.web.boeing.com" in browser_helper.get_current_url()
```

### Basic Test Example

```python
import pytest
from playwright.sync_api import Page, expect

def test_open_browser_and_navigate_to_url(page: Page):
    # Navigate to a URL
    page.goto("https://lcs-dev.web.boeing.com/")
    
    # Verify page loaded
    expect(page).to_have_url(".*lcs-dev\\.web\\.boeing\\.com.*")
```

### Using Browser Helper

```python
from utils.browser_helper import BrowserHelper

def test_use_browser_helper(page: Page):
    browser_helper = BrowserHelper(page)
    
    # Navigate with retry logic
    browser_helper.navigate_to_url("https://lcs-dev.web.boeing.com/")
    
    # Take screenshot
    browser_helper.take_screenshot("test-screenshot")
    
    # Get page information
    title = browser_helper.get_page_title()
    print(f"Page title: {title}")
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the root directory (optional):

```env
BASE_URL=https://lcs-dev.web.boeing.com
ENVIRONMENT=development
TEST_URL=https://lcs-dev.web.boeing.com
HEADLESS=false
SLOW_MO=500
```

### Pytest Configuration

Edit `pytest.ini` to customize:
- Test paths
- Markers
- Report options
- Verbosity

### Conftest.py

Edit `conftest.py` to customize:
- Browser launch arguments
- Base URL
- Page fixtures
- Test setup/teardown

## 📊 Test Reports

After running tests, view the HTML report:

```bash
# Generate HTML report
pytest --html=test-results/report.html

# Open the report
open test-results/report.html
```

Reports are generated in the `test-results/` directory.

## 🎯 Best Practices

1. **Page Object Model**: Create page objects for complex pages
2. **Reusable Utilities**: Use helper functions for common operations
3. **Descriptive Test Names**: Use clear, descriptive test names
4. **Isolation**: Keep tests independent and isolated
5. **Wait Strategies**: Use appropriate wait strategies (networkidle, domcontentloaded)
6. **Screenshots**: Take screenshots for debugging failed tests

## 🔧 Utilities

### BrowserHelper

The `BrowserHelper` class provides common browser operations:

- `navigate_to_url()` - Navigate with retry logic
- `wait_for_page_load()` - Wait for page to fully load
- `take_screenshot()` - Take timestamped screenshots
- `get_current_url()` - Get current page URL
- `get_page_title()` - Get page title
- `is_element_visible()` - Check element visibility
- `wait_for_element()` - Wait for element to appear

### TestConfig

Centralized configuration for:
- Environment URLs
- Timeouts
- Test data
- Browser settings

## 🐛 Debugging

### Visual Debugging
```bash
pytest --headed --pdb
```

### Run with slower speed
```bash
SLOW_MO=1000 pytest --headed
```

### Code Generation
Generate test code by recording interactions:
```bash
playwright codegen https://lcs-dev.web.boeing.com/
```

## 📦 Dependencies

- **pytest**: Testing framework
- **pytest-playwright**: Playwright integration for pytest
- **playwright**: Browser automation library
- **pytest-html**: HTML report generation

## 🤝 Contributing

1. Follow the existing code structure
2. Write descriptive test names
3. Add comments for complex logic
4. Update documentation as needed

## 📄 License

MIT License - See LICENSE file for details

## 🆘 Support

For issues and questions, please contact the Paylime Testing Team.

---

**Happy Testing! 🎉**
