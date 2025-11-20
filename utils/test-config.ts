/**
 * Test Configuration
 * Centralized configuration for test environment
 */

export const TestConfig = {
  // Base URLs for different environments
  urls: {
    development: 'http://localhost:3000',
    staging: 'https://staging.paylime.com',
    production: 'https://lcs-dev.web.boeing.com',
  },

  // Timeouts (in milliseconds)
  timeouts: {
    navigation: 30000,
    element: 10000,
    api: 15000,
  },

  // Test data
  testData: {
    defaultWaitTime: 2000,
    screenshotPath: 'test-results/screenshots',
    videoPath: 'test-results/videos',
  },

  // Browser settings
  browser: {
    viewport: {
      width: 1920,
      height: 1080,
    },
    userAgent: 'Paylime Test Framework',
  },
};

/**
 * Get environment-specific URL
 */
export function getBaseUrl(): string {
  const env = process.env.ENVIRONMENT || 'development';
  return TestConfig.urls[env as keyof typeof TestConfig.urls] || TestConfig.urls.development;
}

