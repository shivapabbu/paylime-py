"""
Pytest configuration and fixtures for Paylime Testing Framework
"""
import pytest
import os
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page


def pytest_addoption(parser):
    """Add custom command line options"""
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Run tests with visible browser (headed mode)"
    )


@pytest.fixture(scope="session")
def browser_type():
    """Browser type to use"""
    return os.getenv("BROWSER", "chromium")


@pytest.fixture(scope="session")
def playwright():
    """Playwright instance"""
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright, browser_type, request):
    """
    Browser instance
    Run in headed mode (visible browser) by default - like Selenium
    """
    # Check for --headed command line option
    headed_option = request.config.getoption("--headed")
    # Also check environment variable (headed option takes precedence)
    headless_env = os.getenv("HEADLESS", "false").lower() == "true"
    
    # If --headed is used, force headless=False
    # Otherwise, if HEADLESS env var is true, use headless mode
    # Default is headed (visible browser) - like Selenium
    headless = not headed_option and headless_env
    
    slow_mo = int(os.getenv("SLOW_MO", "500"))  # 500ms delay between actions
    
    browser_map = {
        "chromium": playwright.chromium,
        "firefox": playwright.firefox,
        "webkit": playwright.webkit,
    }
    
    browser_launcher = browser_map.get(browser_type, playwright.chromium)
    browser_instance = browser_launcher.launch(
        headless=headless,
        slow_mo=slow_mo,
    )
    
    yield browser_instance
    browser_instance.close()


@pytest.fixture(scope="function")
def context(browser):
    """Browser context"""
    context = browser.new_context(
        viewport={"width": 1920, "height": 1080}
    )
    context.set_default_timeout(30000)
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context):
    """
    Page instance
    Configure page with base URL and default settings
    """
    page = context.new_page()
    yield page
    page.close()


@pytest.fixture(scope="session")
def base_url():
    """Base URL for tests"""
    return os.getenv("BASE_URL", "https://lcs-dev.web.boeing.com")
