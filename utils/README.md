# Utils Directory

This directory contains utility functions and helper classes used across tests.

## Files

### browser_helper.py

The `BrowserHelper` class provides reusable browser operations:

- **Navigation**: Navigate to URLs with retry logic
- **Page Loading**: Wait for pages to fully load
- **Screenshots**: Take timestamped screenshots
- **Element Operations**: Check visibility, wait for elements
- **Page Information**: Get URL, title, and other page metadata

#### Usage Example

```python
from utils.browser_helper import BrowserHelper

def test_example(page: Page):
    helper = BrowserHelper(page)
    helper.navigate_to_url("https://example.com")
    helper.take_screenshot("my-test")
```

### test_config.py

Centralized configuration for the test framework:

- **URLs**: Environment-specific base URLs
- **Timeouts**: Default timeout values
- **Test Data**: Common test data and paths
- **Browser Settings**: Viewport, user agent, etc.

#### Usage Example

```python
from utils.test_config import TestConfig, get_base_url

url = get_base_url()
timeout = TestConfig.TIMEOUTS["navigation"]
```

## Adding New Utilities

When adding new utility files:

1. Follow the existing naming convention (`*_helper.py` or `*_config.py`)
2. Export classes or functions for reusability
3. Add docstrings for documentation
4. Update this README with usage examples

## Best Practices

1. **Single Responsibility**: Each utility should have a clear purpose
2. **Reusability**: Write utilities that can be used across multiple tests
3. **Error Handling**: Include proper error handling and logging
4. **Type Hints**: Use type hints for better code clarity
5. **Documentation**: Add docstrings explaining complex logic
