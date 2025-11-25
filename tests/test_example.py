"""
Example Test Suite
Basic examples and templates
"""
import pytest
from playwright.sync_api import Page, expect


class TestExample:
    """Example tests"""
    
    def test_open_browser_and_navigate_to_url(self, page: Page):
        """Test opening browser and navigating to URL"""
        # Navigate to Boeing LCS Dev URL
        page.goto("https://lcs-dev.web.boeing.com/")
        
        # Verify page loaded
        expect(page).to_have_url(".*lcs-dev\\.web\\.boeing\\.com.*")
        
        # Take a screenshot for verification
        import os
        os.makedirs("test-results", exist_ok=True)
        page.screenshot(path="test-results/example-page.png")
    
    def test_verify_page_content(self, page: Page):
        """Test verifying page content"""
        page.goto("https://lcs-dev.web.boeing.com/")
        page.wait_for_load_state("networkidle")
        
        # Check for Boeing/LCS content
        boeing_text = page.get_by_text("Boeing", exact=False).first
        if boeing_text.is_visible(timeout=10000):
            print("Boeing/LCS content found")
    
    def test_handle_page_interactions(self, page: Page):
        """Test handling page interactions"""
        page.goto("https://lcs-dev.web.boeing.com/")
        page.wait_for_load_state("networkidle")
        
        # Example: Click on a link if it exists
        first_link = page.locator("a").first
        if first_link.is_visible(timeout=5000):
            first_link.click()
            page.wait_for_load_state("networkidle")

