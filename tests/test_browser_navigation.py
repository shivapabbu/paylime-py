"""
Browser Navigation Test Suite
Tests for opening URLs and navigating between pages
"""
import pytest
import os
from playwright.sync_api import Page, expect


class TestBrowserNavigation:
    """Browser Navigation Tests"""
    
    def test_open_and_verify_url(self, page: Page):
        """Test opening and verifying URL"""
        url = os.getenv("TEST_URL", "https://lcs-dev.web.boeing.com/")
        
        # Open the URL
        page.goto(url)
        
        # Wait for page to load
        page.wait_for_load_state("networkidle")
        
        # Verify URL is correct
        assert "lcs-dev.web.boeing.com" in page.url
        
        # Log the current URL
        print(f"Successfully opened URL: {page.url}")
    
    def test_handle_page_load_timeout_gracefully(self, page: Page):
        """Test handling page load timeout gracefully"""
        # Set a timeout for navigation
        page.goto(
            "https://lcs-dev.web.boeing.com/",
            wait_until="domcontentloaded",
            timeout=30000
        )
        
        # Verify page is loaded
        expect(page).to_have_url(".*lcs-dev\\.web\\.boeing\\.com.*")
    
    def test_verify_page_title_and_meta_information(self, page: Page):
        """Test verifying page title and meta information"""
        page.goto("https://lcs-dev.web.boeing.com/")
        
        # Check page title
        title = page.title()
        assert title
        print(f"Page Title: {title}")
        
        # Check if page has viewport meta tag
        viewport = page.locator('meta[name="viewport"]').count()
        print(f"Viewport meta tags found: {viewport}")

