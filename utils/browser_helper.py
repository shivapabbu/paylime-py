"""
Browser Helper Utilities
Reusable functions for common browser operations
"""
from playwright.sync_api import Page
from datetime import datetime
import os


class BrowserHelper:
    """Helper class for browser operations"""
    
    def __init__(self, page: Page):
        self.page = page
    
    def navigate_to_url(self, url: str, retries: int = 3):
        """
        Navigate to a URL with retry logic
        
        Args:
            url: The URL to navigate to
            retries: Number of retry attempts (default: 3)
        """
        for i in range(retries):
            try:
                self.page.goto(url, wait_until="networkidle", timeout=30000)
                print(f"Successfully navigated to: {url}")
                return
            except Exception as error:
                if i == retries - 1:
                    raise error
                print(f"Navigation attempt {i + 1} failed, retrying...")
                self.page.wait_for_timeout(1000)
    
    def wait_for_page_load(self):
        """Wait for page to be fully loaded"""
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_load_state("domcontentloaded")
    
    def take_screenshot(self, name: str):
        """
        Take a screenshot with timestamp
        
        Args:
            name: Screenshot name (without extension)
        """
        timestamp = datetime.now().isoformat().replace(":", "-").replace(".", "-")
        screenshot_dir = "test-results/screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        
        self.page.screenshot(
            path=f"{screenshot_dir}/{name}-{timestamp}.png",
            full_page=True
        )
    
    def get_current_url(self) -> str:
        """Get current page URL"""
        return self.page.url
    
    def get_page_title(self) -> str:
        """Get page title"""
        return self.page.title()
    
    def is_element_visible(self, selector: str) -> bool:
        """
        Check if element is visible
        
        Args:
            selector: CSS selector or text
        """
        try:
            element = self.page.locator(selector).first
            return element.is_visible(timeout=5000)
        except Exception:
            return False
    
    def wait_for_element(self, selector: str, timeout: int = 10000):
        """
        Wait for element to appear
        
        Args:
            selector: CSS selector or text
            timeout: Timeout in milliseconds
        """
        self.page.wait_for_selector(selector, state="visible", timeout=timeout)

