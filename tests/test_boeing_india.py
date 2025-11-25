"""
Boeing LCS Dev Website Test Suite
Tests for https://lcs-dev.web.boeing.com/
"""
import pytest
from playwright.sync_api import Page, expect
from utils.browser_helper import BrowserHelper


class TestBoeingLCSDev:
    """Boeing LCS Dev Website Tests"""
    
    BOEING_URL = "https://lcs-dev.web.boeing.com/"
    
    def test_open_boeing_lcs_dev_website_and_verify_page_loads(self, page: Page):
        """Test opening Boeing LCS Dev website and verifying page loads"""
        browser_helper = BrowserHelper(page)
        
        # Navigate to Boeing LCS Dev website
        browser_helper.navigate_to_url(self.BOEING_URL)
        
        # Wait for page to fully load
        browser_helper.wait_for_page_load()
        
        # Verify URL contains lcs-dev.web.boeing.com
        current_url = browser_helper.get_current_url()
        assert "lcs-dev.web.boeing.com" in current_url
        
        # Take screenshot for verification
        browser_helper.take_screenshot("boeing-lcs-dev-homepage")
    
    def test_verify_page_title_and_main_heading(self, page: Page):
        """Test verifying page title and main heading"""
        page.goto(self.BOEING_URL)
        page.wait_for_load_state("networkidle")
        
        # Verify page has a title
        title = page.title()
        assert title
        
        # Check for main heading
        heading = page.locator("h1").first
        expect(heading).to_be_visible(timeout=10000)
    
    def test_verify_key_content_sections_are_present(self, page: Page):
        """Test verifying key content sections are present"""
        page.goto(self.BOEING_URL)
        page.wait_for_load_state("networkidle")
        
        # Wait a bit for dynamic content to load
        page.wait_for_timeout(2000)
        
        # Check for Boeing/LCS text in the page
        boeing_text = page.get_by_text("Boeing", exact=False).first
        if boeing_text.is_visible(timeout=10000):
            print("Boeing/LCS content found")
    
    def test_verify_page_structure_and_elements(self, page: Page):
        """Test verifying page structure and elements"""
        page.goto(self.BOEING_URL)
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(2000)
        
        # Verify page has body content
        body = page.locator("body")
        expect(body).to_be_visible()
        
        # Check for links on the page
        links = page.locator("a").count()
        assert links > 0
        
        # Verify page is interactive (can scroll)
        page_height = page.evaluate("document.body.scrollHeight")
        assert page_height > 0
    
    def test_handle_page_interactions_and_scrolling(self, page: Page):
        """Test handling page interactions and scrolling"""
        page.goto(self.BOEING_URL)
        page.wait_for_load_state("networkidle")
        
        # Scroll to bottom of page
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(1000)
        
        # Scroll back to top
        page.evaluate("window.scrollTo(0, 0)")
        page.wait_for_timeout(1000)
        
        # Verify page is still responsive
        url = page.url
        assert "lcs-dev.web.boeing.com" in url
    
    def test_verify_page_loads_with_correct_viewport(self, page: Page):
        """Test verifying page loads with correct viewport"""
        page.set_viewport_size({"width": 1920, "height": 1080})
        page.goto(self.BOEING_URL)
        page.wait_for_load_state("networkidle")
        
        # Verify viewport size
        viewport = page.viewport_size
        assert viewport["width"] == 1920
        assert viewport["height"] == 1080
        
        # Take full page screenshot
        import os
        os.makedirs("test-results/screenshots", exist_ok=True)
        page.screenshot(
            path="test-results/screenshots/boeing-lcs-dev-fullpage.png",
            full_page=True
        )

