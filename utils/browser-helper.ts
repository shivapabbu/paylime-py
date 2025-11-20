import { Page, BrowserContext } from '@playwright/test';

/**
 * Browser Helper Utilities
 * Reusable functions for common browser operations
 */
export class BrowserHelper {
  constructor(private page: Page) {}

  /**
   * Navigate to a URL with retry logic
   * @param url - The URL to navigate to
   * @param retries - Number of retry attempts (default: 3)
   */
  async navigateToUrl(url: string, retries: number = 3): Promise<void> {
    for (let i = 0; i < retries; i++) {
      try {
        await this.page.goto(url, { waitUntil: 'networkidle', timeout: 30000 });
        console.log(`Successfully navigated to: ${url}`);
        return;
      } catch (error) {
        if (i === retries - 1) throw error;
        console.log(`Navigation attempt ${i + 1} failed, retrying...`);
        await this.page.waitForTimeout(1000);
      }
    }
  }

  /**
   * Wait for page to be fully loaded
   */
  async waitForPageLoad(): Promise<void> {
    await this.page.waitForLoadState('networkidle');
    await this.page.waitForLoadState('domcontentloaded');
  }

  /**
   * Take a screenshot with timestamp
   * @param name - Screenshot name (without extension)
   */
  async takeScreenshot(name: string): Promise<void> {
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
    await this.page.screenshot({ 
      path: `test-results/screenshots/${name}-${timestamp}.png`,
      fullPage: true 
    });
  }

  /**
   * Get current page URL
   */
  getCurrentUrl(): string {
    return this.page.url();
  }

  /**
   * Get page title
   */
  async getPageTitle(): Promise<string> {
    return await this.page.title();
  }

  /**
   * Check if element is visible
   * @param selector - CSS selector or text
   */
  async isElementVisible(selector: string): Promise<boolean> {
    try {
      const element = this.page.locator(selector).first();
      return await element.isVisible({ timeout: 5000 });
    } catch {
      return false;
    }
  }

  /**
   * Wait for element to appear
   * @param selector - CSS selector or text
   * @param timeout - Timeout in milliseconds
   */
  async waitForElement(selector: string, timeout: number = 10000): Promise<void> {
    await this.page.waitForSelector(selector, { state: 'visible', timeout });
  }
}

