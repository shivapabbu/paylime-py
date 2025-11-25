"""
Boeing LCS Dev Interactive Test Suite
Selenium-like visible browser tests with navigation
Run with: pytest tests/test_boeing_lcs_interactive.py --headed
"""
import os
import pytest
from playwright.sync_api import Page, expect
from utils.browser_helper import BrowserHelper


class TestBoeingLCSInteractive:
    """Boeing LCS Dev Interactive Browser Tests"""
    
    BOEING_URL = "https://lcs-dev.web.boeing.com/"
    
    def test_open_browser_and_navigate_to_boeing_lcs_dev_website(self, page: Page):
        """Test opening browser and navigating to Boeing LCS Dev website"""
        browser_helper = BrowserHelper(page)
        
        print("🌐 Opening browser...")
        print(f"📍 Navigating to: {self.BOEING_URL}")
        
        # Navigate to Boeing LCS Dev website
        browser_helper.navigate_to_url(self.BOEING_URL)
        
        # Wait for page to fully load
        browser_helper.wait_for_page_load()
        
        # Verify URL contains lcs-dev.web.boeing.com
        current_url = browser_helper.get_current_url()
        assert "lcs-dev.web.boeing.com" in current_url
        
        print(f"✅ Successfully opened: {current_url}")
        
        # Wait a bit so you can see the page
        page.wait_for_timeout(2000)
        
        # Take screenshot for verification
        browser_helper.take_screenshot("boeing-lcs-homepage")
        print("📸 Screenshot taken")
    
    def test_verify_page_loads_and_display_content(self, page: Page):
        """Test verifying page loads and displays content"""
        print("🌐 Opening browser...")
        
        # Navigate to the website
        page.goto(self.BOEING_URL, wait_until="networkidle")
        print("✅ Page loaded")
        
        # Wait to see the page
        page.wait_for_timeout(2000)
        
        # Verify page has a title
        title = page.title()
        assert title
        print(f"📄 Page Title: {title}")
        
        # Check for main heading
        heading = page.locator("h1").first
        if heading.is_visible(timeout=10000):
            heading_text = heading.text_content()
            print(f"📝 Main Heading: {heading_text}")
        
        # Wait to see the content
        page.wait_for_timeout(2000)
    
    def test_navigate_and_interact_with_page_elements(self, page: Page):
        """Test navigating and interacting with page elements"""
        print("🌐 Opening browser...")
        
        # Navigate to the website
        page.goto(self.BOEING_URL)
        page.wait_for_load_state("networkidle")
        print("✅ Initial page loaded")
        
        # Wait to see the page
        page.wait_for_timeout(2000)
        
        # Scroll down to see more content
        print("⬇️ Scrolling down...")
        page.evaluate("window.scrollTo(0, 500)")
        page.wait_for_timeout(2000)
        
        # Scroll back up
        print("⬆️ Scrolling up...")
        page.evaluate("window.scrollTo(0, 0)")
        page.wait_for_timeout(2000)
        
        # Check for links and try to hover over first link
        links = page.locator("a").count()
        print(f"🔗 Found {links} links on the page")
        
        if links > 0:
            first_link = page.locator("a").first
            if first_link.is_visible(timeout=5000):
                print("🖱️ Hovering over first link...")
                first_link.hover()
                page.wait_for_timeout(1500)
        
        # Verify page is still responsive
        url = page.url
        assert "lcs-dev.web.boeing.com" in url
        print(f"✅ Navigation test completed. Current URL: {url}")
    
    def test_page_navigation_and_url_changes(self, page: Page):
        """Test page navigation and URL changes"""
        print("🌐 Opening browser...")
        
        # Navigate to the website
        page.goto(self.BOEING_URL)
        page.wait_for_load_state("networkidle")
        print(f"📍 Current URL: {page.url}")
        
        # Wait to see the page
        page.wait_for_timeout(2000)
        
        # Get all clickable links
        links = page.locator("a[href]")
        link_count = links.count()
        print(f"🔗 Found {link_count} clickable links")
        
        # Try clicking on a link if available (but don't navigate away)
        if link_count > 0:
            # Find a link that might be on the same domain
            for i in range(min(link_count, 10)):
                link = links.nth(i)
                href = link.get_attribute("href")
                
                if href and (href.startswith("/") or "lcs-dev.web.boeing.com" in href):
                    print(f"🖱️ Clicking on link: {href}")
                    try:
                        link.click(timeout=5000)
                        page.wait_for_timeout(2000)
                        print(f"📍 Navigated to: {page.url}")
                        break
                    except Exception as e:
                        print(f"⚠️ Could not click link, trying next...")
        
        # Verify we're still on a Boeing domain
        final_url = page.url
        assert "boeing.com" in final_url
        print(f"✅ Final URL: {final_url}")
    
    def test_full_page_interaction_flow(self, page: Page):
        """Test demonstrating full page interaction flow"""
        print("🌐 Starting full interaction flow...")
        
        # Step 1: Open the website
        print("📍 Step 1: Opening website...")
        page.goto(self.BOEING_URL)
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(2000)
        print(f"✅ Opened: {page.url}")
        
        # Step 2: Check page dimensions
        print("📏 Step 2: Checking page dimensions...")
        dimensions = page.evaluate("""() => ({
            width: window.innerWidth,
            height: window.innerHeight,
            scrollHeight: document.body.scrollHeight
        })""")
        print(f"📐 Viewport: {dimensions['width']}x{dimensions['height']}, Page Height: {dimensions['scrollHeight']}px")
        page.wait_for_timeout(1000)
        
        # Step 3: Scroll through the page
        print("⬇️ Step 3: Scrolling through page...")
        scroll_steps = 5
        scroll_amount = dimensions["scrollHeight"] / scroll_steps
        
        for i in range(1, scroll_steps + 1):
            page.evaluate(f"window.scrollTo(0, {scroll_amount * i})")
            page.wait_for_timeout(1000)
            print(f"   Scrolled to position {int(scroll_amount * i)}px")
        
        # Step 4: Scroll back to top
        print("⬆️ Step 4: Scrolling back to top...")
        page.evaluate("window.scrollTo(0, 0)")
        page.wait_for_timeout(2000)
        
        # Step 5: Take final screenshot
        print("📸 Step 5: Taking screenshot...")
        os.makedirs("test-results/screenshots", exist_ok=True)
        page.screenshot(
            path="test-results/screenshots/boeing-lcs-full-interaction.png",
            full_page=True
        )
        
        print("✅ Full interaction flow completed successfully!")

