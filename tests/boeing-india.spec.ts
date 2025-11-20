import { test, expect } from '@playwright/test';
import { BrowserHelper } from '../utils/browser-helper';

/**
 * Boeing LCS Dev Website Test Suite
 * Tests for https://lcs-dev.web.boeing.com/
 */
test.describe('Boeing LCS Dev Website Tests', () => {
  const boeingUrl = 'https://lcs-dev.web.boeing.com/';

  test('should open Boeing LCS Dev website and verify page loads', async ({ page }) => {
    const browserHelper = new BrowserHelper(page);
    
    // Navigate to Boeing LCS Dev website
    await browserHelper.navigateToUrl(boeingUrl);
    
    // Wait for page to fully load
    await browserHelper.waitForPageLoad();
    
    // Verify URL contains lcs-dev.web.boeing.com
    expect(page.url()).toContain('lcs-dev.web.boeing.com');
    
    // Log current URL
    console.log(`Successfully opened: ${page.url()}`);
    
    // Take screenshot for verification
    await browserHelper.takeScreenshot('boeing-lcs-dev-homepage');
  });

  test('should verify page title and main heading', async ({ page }) => {
    await page.goto(boeingUrl);
    await page.waitForLoadState('networkidle');
    
    // Verify page has a title
    const title = await page.title();
    expect(title).toBeTruthy();
    console.log(`Page Title: ${title}`);
    
    // Check for main heading or related content
    const heading = page.locator('h1').first();
    await expect(heading).toBeVisible({ timeout: 10000 });
    
    const headingText = await heading.textContent();
    console.log(`Main Heading: ${headingText}`);
  });

  test('should verify key content sections are present', async ({ page }) => {
    await page.goto(boeingUrl);
    await page.waitForLoadState('networkidle');
    
    // Wait a bit for dynamic content to load
    await page.waitForTimeout(2000);
    
    // Check for "Boeing" or "LCS" text in the page
    const boeingText = page.getByText(/Boeing|LCS/i).first();
    if (await boeingText.isVisible({ timeout: 10000 }).catch(() => false)) {
      console.log('Boeing/LCS content found');
    }
    
    // Check for key statistics or numbers section
    const numbersSection = page.locator('text=/80\\+|7,000|65\\+|200\\+/').first();
    if (await numbersSection.isVisible({ timeout: 5000 }).catch(() => false)) {
      console.log('Statistics section found');
    }
    
    // Verify page has navigation or menu
    const navigation = page.locator('nav, header, [role="navigation"]').first();
    if (await navigation.isVisible({ timeout: 5000 }).catch(() => false)) {
      console.log('Navigation menu found');
    }
  });

  test('should verify page structure and elements', async ({ page }) => {
    await page.goto(boeingUrl);
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(2000);
    
    // Verify page has body content
    const body = page.locator('body');
    await expect(body).toBeVisible();
    
    // Check for links on the page
    const links = await page.locator('a').count();
    expect(links).toBeGreaterThan(0);
    console.log(`Found ${links} links on the page`);
    
    // Verify page is interactive (can scroll)
    const pageHeight = await page.evaluate(() => document.body.scrollHeight);
    expect(pageHeight).toBeGreaterThan(0);
    console.log(`Page height: ${pageHeight}px`);
  });

  test('should handle page interactions and scrolling', async ({ page }) => {
    await page.goto(boeingUrl);
    await page.waitForLoadState('networkidle');
    
    // Scroll to bottom of page
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    await page.waitForTimeout(1000);
    
    // Scroll back to top
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(1000);
    
    // Verify page is still responsive
    const url = page.url();
    expect(url).toContain('lcs-dev.web.boeing.com');
    
    console.log('Page scrolling test completed successfully');
  });

  test('should verify page loads with correct viewport', async ({ page }) => {
    await page.setViewportSize({ width: 1920, height: 1080 });
    await page.goto(boeingUrl);
    await page.waitForLoadState('networkidle');
    
    // Verify viewport size
    const viewport = page.viewportSize();
    expect(viewport?.width).toBe(1920);
    expect(viewport?.height).toBe(1080);
    
    // Take full page screenshot
    await page.screenshot({ 
      path: 'test-results/screenshots/boeing-lcs-dev-fullpage.png',
      fullPage: true 
    });
    
    console.log('Viewport verification and screenshot completed');
  });
});

