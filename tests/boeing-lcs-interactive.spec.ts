import { test, expect } from '@playwright/test';
import { BrowserHelper } from '../utils/browser-helper';

/**
 * Boeing LCS Dev Interactive Test Suite
 * Selenium-like visible browser tests with navigation
 * Run with: npm run test:headed
 */
test.describe('Boeing LCS Dev - Interactive Browser Tests', () => {
  const boeingUrl = 'https://lcs-dev.web.boeing.com/';

  test('should open browser and navigate to Boeing LCS Dev website', async ({ page }) => {
    const browserHelper = new BrowserHelper(page);
    
    console.log('🌐 Opening browser...');
    console.log(`📍 Navigating to: ${boeingUrl}`);
    
    // Navigate to Boeing LCS Dev website
    await browserHelper.navigateToUrl(boeingUrl);
    
    // Wait for page to fully load
    await browserHelper.waitForPageLoad();
    
    // Verify URL contains lcs-dev.web.boeing.com
    const currentUrl = browserHelper.getCurrentUrl();
    expect(currentUrl).toContain('lcs-dev.web.boeing.com');
    
    console.log(`✅ Successfully opened: ${currentUrl}`);
    
    // Wait a bit so you can see the page
    await page.waitForTimeout(2000);
    
    // Take screenshot for verification
    await browserHelper.takeScreenshot('boeing-lcs-homepage');
    console.log('📸 Screenshot taken');
  });

  test('should verify page loads and display content', async ({ page }) => {
    console.log('🌐 Opening browser...');
    
    // Navigate to the website
    await page.goto(boeingUrl, { waitUntil: 'networkidle' });
    console.log('✅ Page loaded');
    
    // Wait to see the page
    await page.waitForTimeout(2000);
    
    // Verify page has a title
    const title = await page.title();
    expect(title).toBeTruthy();
    console.log(`📄 Page Title: ${title}`);
    
    // Check for main heading
    const heading = page.locator('h1').first();
    if (await heading.isVisible({ timeout: 10000 }).catch(() => false)) {
      const headingText = await heading.textContent();
      console.log(`📝 Main Heading: ${headingText}`);
    }
    
    // Wait to see the content
    await page.waitForTimeout(2000);
  });

  test('should navigate and interact with page elements', async ({ page }) => {
    console.log('🌐 Opening browser...');
    
    // Navigate to the website
    await page.goto(boeingUrl);
    await page.waitForLoadState('networkidle');
    console.log('✅ Initial page loaded');
    
    // Wait to see the page
    await page.waitForTimeout(2000);
    
    // Scroll down to see more content
    console.log('⬇️ Scrolling down...');
    await page.evaluate(() => window.scrollTo(0, 500));
    await page.waitForTimeout(2000);
    
    // Scroll back up
    console.log('⬆️ Scrolling up...');
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(2000);
    
    // Check for links and try to hover over first link
    const links = await page.locator('a').count();
    console.log(`🔗 Found ${links} links on the page`);
    
    if (links > 0) {
      const firstLink = page.locator('a').first();
      if (await firstLink.isVisible({ timeout: 5000 }).catch(() => false)) {
        console.log('🖱️ Hovering over first link...');
        await firstLink.hover();
        await page.waitForTimeout(1500);
      }
    }
    
    // Verify page is still responsive
    const url = page.url();
    expect(url).toContain('lcs-dev.web.boeing.com');
    console.log(`✅ Navigation test completed. Current URL: ${url}`);
  });

  test('should test page navigation and URL changes', async ({ page }) => {
    console.log('🌐 Opening browser...');
    
    // Navigate to the website
    await page.goto(boeingUrl);
    await page.waitForLoadState('networkidle');
    console.log(`📍 Current URL: ${page.url()}`);
    
    // Wait to see the page
    await page.waitForTimeout(2000);
    
    // Get all clickable links
    const links = page.locator('a[href]');
    const linkCount = await links.count();
    console.log(`🔗 Found ${linkCount} clickable links`);
    
    // Try clicking on a link if available (but don't navigate away)
    if (linkCount > 0) {
      // Find a link that might be on the same domain
      for (let i = 0; i < Math.min(linkCount, 10); i++) {
        const link = links.nth(i);
        const href = await link.getAttribute('href').catch(() => null);
        
        if (href && (href.startsWith('/') || href.includes('lcs-dev.web.boeing.com'))) {
          console.log(`🖱️ Clicking on link: ${href}`);
          try {
            await link.click({ timeout: 5000 });
            await page.waitForTimeout(2000);
            console.log(`📍 Navigated to: ${page.url()}`);
            break;
          } catch (e) {
            console.log(`⚠️ Could not click link, trying next...`);
          }
        }
      }
    }
    
    // Verify we're still on a Boeing domain
    const finalUrl = page.url();
    expect(finalUrl).toContain('boeing.com');
    console.log(`✅ Final URL: ${finalUrl}`);
  });

  test('should demonstrate full page interaction flow', async ({ page }) => {
    console.log('🌐 Starting full interaction flow...');
    
    // Step 1: Open the website
    console.log('📍 Step 1: Opening website...');
    await page.goto(boeingUrl);
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(2000);
    console.log(`✅ Opened: ${page.url()}`);
    
    // Step 2: Check page dimensions
    console.log('📏 Step 2: Checking page dimensions...');
    const dimensions = await page.evaluate(() => ({
      width: window.innerWidth,
      height: window.innerHeight,
      scrollHeight: document.body.scrollHeight
    }));
    console.log(`📐 Viewport: ${dimensions.width}x${dimensions.height}, Page Height: ${dimensions.scrollHeight}px`);
    await page.waitForTimeout(1000);
    
    // Step 3: Scroll through the page
    console.log('⬇️ Step 3: Scrolling through page...');
    const scrollSteps = 5;
    const scrollAmount = dimensions.scrollHeight / scrollSteps;
    
    for (let i = 1; i <= scrollSteps; i++) {
      await page.evaluate((y) => window.scrollTo(0, y), scrollAmount * i);
      await page.waitForTimeout(1000);
      console.log(`   Scrolled to position ${Math.round(scrollAmount * i)}px`);
    }
    
    // Step 4: Scroll back to top
    console.log('⬆️ Step 4: Scrolling back to top...');
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(2000);
    
    // Step 5: Take final screenshot
    console.log('📸 Step 5: Taking screenshot...');
    await page.screenshot({ 
      path: 'test-results/screenshots/boeing-lcs-full-interaction.png',
      fullPage: true 
    });
    
    console.log('✅ Full interaction flow completed successfully!');
  });
});

