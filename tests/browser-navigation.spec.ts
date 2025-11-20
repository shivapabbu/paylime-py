import { test, expect } from '@playwright/test';

/**
 * Browser Navigation Test Suite
 * Tests for opening URLs and navigating between pages
 */
test.describe('Browser Navigation Tests', () => {
  
  test('should open and verify URL', async ({ page }) => {
    const url = process.env.TEST_URL || 'https://lcs-dev.web.boeing.com/';
    
    // Open the URL
    await page.goto(url);
    
    // Wait for page to load
    await page.waitForLoadState('networkidle');
    
    // Verify URL is correct
    expect(page.url()).toContain('lcs-dev.web.boeing.com');
    
    // Log the current URL
    console.log(`Successfully opened URL: ${page.url()}`);
  });

  test('should handle page load timeout gracefully', async ({ page }) => {
    // Set a timeout for navigation
    await page.goto('https://lcs-dev.web.boeing.com/', { 
      waitUntil: 'domcontentloaded',
      timeout: 30000 
    });
    
    // Verify page is loaded
    await expect(page).toHaveURL(/lcs-dev\.web\.boeing\.com/);
  });

  test('should verify page title and meta information', async ({ page }) => {
    await page.goto('https://lcs-dev.web.boeing.com/');
    
    // Check page title
    const title = await page.title();
    expect(title).toBeTruthy();
    console.log(`Page Title: ${title}`);
    
    // Check if page has viewport meta tag
    const viewport = await page.locator('meta[name="viewport"]').count();
    console.log(`Viewport meta tags found: ${viewport}`);
  });
});

