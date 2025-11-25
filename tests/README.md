# Tests Directory

This directory contains all test files for the Paylime Testing Framework (Python).

## Test File Naming Convention

- Use descriptive names starting with `test_` and ending with `.py`
- Example: `test_login.py`, `test_checkout.py`, `test_user_profile.py`

## Test Structure

Each test file should follow this structure:

```python
import pytest
from playwright.sync_api import Page, expect

class TestFeatureName:
    """Feature Name Tests"""
    
    def test_should_perform_specific_action(self, page: Page):
        """Test description"""
        # Test implementation
        page.goto("https://example.com")
        expect(page).to_have_url(".*example.*")
```

## Test Organization

- **test_boeing_lcs_interactive.py**: Interactive browser tests with visible navigation
- **test_boeing_india.py**: Boeing LCS Dev website tests
- **test_browser_navigation.py**: Browser navigation and URL opening tests
- **test_example.py**: Basic examples and templates

## Best Practices

1. **One feature per file**: Group related tests in the same file
2. **Descriptive names**: Test names should clearly describe what they test
3. **Setup/Teardown**: Use pytest fixtures for common setup
4. **Isolation**: Each test should be independent
5. **Assertions**: Always include meaningful assertions

## Running Specific Tests

```bash
# Run a specific test file
pytest tests/test_example.py

# Run tests matching a pattern
pytest -k "boeing"

# Run a specific test class
pytest tests/test_boeing_india.py::TestBoeingLCSDev

# Run a specific test method
pytest tests/test_boeing_india.py::TestBoeingLCSDev::test_open_boeing_lcs_dev_website_and_verify_page_loads

# Run with visible browser
pytest tests/test_boeing_lcs_interactive.py --headed
```

## Test Markers

You can use pytest markers to categorize tests:

```python
import pytest

@pytest.mark.smoke
def test_smoke_test(page: Page):
    """Smoke test"""
    pass

@pytest.mark.regression
def test_regression_test(page: Page):
    """Regression test"""
    pass
```

Run marked tests:
```bash
pytest -m smoke
pytest -m regression
```
