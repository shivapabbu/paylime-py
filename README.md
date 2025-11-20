# Paylime Testing Framework

A modern, well-organized browser automation testing framework built with Playwright and TypeScript. This framework provides a clean structure for writing, organizing, and executing browser-based tests.

## 🚀 Features

- **Modern Browser Automation**: Built on Playwright for fast and reliable browser testing
- **TypeScript Support**: Full TypeScript support for type-safe test development
- **Clean Organization**: Well-structured project layout following industry best practices
- **Multiple Browser Support**: Test across Chromium, Firefox, and WebKit
- **Mobile Testing**: Built-in support for mobile viewport testing
- **Comprehensive Reporting**: HTML reports, screenshots, and video recordings
- **Reusable Utilities**: Helper functions and utilities for common operations

## 📋 Prerequisites

- Node.js (v18 or higher)
- npm or yarn package manager

## 🛠️ Installation

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Install Playwright browsers:**
   ```bash
   npm run install:browsers
   ```

## 📁 Project Structure

```
paylime-test/
├── tests/                    # Test files
│   ├── boeing-india.spec.ts # Boeing LCS Dev website test (sample)
│   ├── example.spec.ts      # Example test suite
│   └── browser-navigation.spec.ts  # Browser navigation tests
├── utils/                    # Utility functions and helpers
│   ├── browser-helper.ts    # Browser operation utilities
│   └── test-config.ts       # Test configuration
├── playwright.config.ts      # Playwright configuration
├── tsconfig.json            # TypeScript configuration
├── package.json             # Project dependencies
└── README.md               # This file
```

## 🧪 Running Tests

### Run Interactive Tests (Selenium-like - Visible Browser) ⭐
**This is what you want!** Opens browser visibly so you can see all navigation:

```bash
# Run interactive Boeing LCS tests with visible browser
npm run test:interactive

# Or run all Boeing tests with visible browser
npm run test:boeing

# Or run any test with visible browser
npm run test:visible
```

### Run all tests
```bash
npm test
```

### Run tests in headed mode (visible browser)
```bash
npm run test:headed
```

### Run tests with UI mode (interactive)
```bash
npm run test:ui
```

### Run tests in debug mode
```bash
npm run test:debug
```

### Run specific test file
```bash
npx playwright test tests/example.spec.ts
```

### Run tests for specific browser
```bash
npx playwright test --project=chromium
```

## 📝 Writing Tests

### Sample Test - Boeing LCS Dev Website

The framework includes a sample test for the Boeing LCS Dev website (`https://lcs-dev.web.boeing.com/`):

```typescript
import { test, expect } from '@playwright/test';

test('should open Boeing LCS Dev website and verify page loads', async ({ page }) => {
  // Navigate to Boeing LCS Dev website
  await page.goto('https://lcs-dev.web.boeing.com/');
  
  // Wait for page to load
  await page.waitForLoadState('networkidle');
  
  // Verify URL contains lcs-dev.web.boeing.com
  expect(page.url()).toContain('lcs-dev.web.boeing.com');
});
```

Run the sample test:
```bash
npx playwright test tests/boeing-india.spec.ts
```

### Basic Test Example

```typescript
import { test, expect } from '@playwright/test';

test('should open browser and navigate to URL', async ({ page }) => {
  // Navigate to a URL
  await page.goto('https://lcs-dev.web.boeing.com/');
  
  // Verify page loaded
  await expect(page).toHaveURL(/lcs-dev\.web\.boeing\.com/);
});
```

### Using Browser Helper

```typescript
import { test } from '@playwright/test';
import { BrowserHelper } from '../utils/browser-helper';

test('should use browser helper', async ({ page }) => {
  const browserHelper = new BrowserHelper(page);
  
  // Navigate with retry logic
  await browserHelper.navigateToUrl('https://example.com');
  
  // Take screenshot
  await browserHelper.takeScreenshot('test-screenshot');
  
  // Get page information
  const title = await browserHelper.getPageTitle();
  console.log(`Page title: ${title}`);
});
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
BASE_URL=https://lcs-dev.web.boeing.com
ENVIRONMENT=development
TEST_URL=https://lcs-dev.web.boeing.com
```

### Playwright Configuration

Edit `playwright.config.ts` to customize:
- Test directory
- Browser projects
- Timeouts
- Screenshots and videos
- Base URL

## 📊 Test Reports

After running tests, view the HTML report:

```bash
npm run test:report
```

Reports are generated in the `playwright-report/` directory.

## 🎯 Best Practices

1. **Page Object Model**: Create page objects for complex pages
2. **Reusable Utilities**: Use helper functions for common operations
3. **Descriptive Test Names**: Use clear, descriptive test names
4. **Isolation**: Keep tests independent and isolated
5. **Wait Strategies**: Use appropriate wait strategies (networkidle, domcontentloaded)
6. **Screenshots**: Take screenshots for debugging failed tests

## 🔧 Utilities

### BrowserHelper

The `BrowserHelper` class provides common browser operations:

- `navigateToUrl()` - Navigate with retry logic
- `waitForPageLoad()` - Wait for page to fully load
- `takeScreenshot()` - Take timestamped screenshots
- `getCurrentUrl()` - Get current page URL
- `getPageTitle()` - Get page title
- `isElementVisible()` - Check element visibility
- `waitForElement()` - Wait for element to appear

### TestConfig

Centralized configuration for:
- Environment URLs
- Timeouts
- Test data
- Browser settings

## 🐛 Debugging

### Visual Debugging
```bash
npm run test:debug
```

### Code Generation
Generate test code by recording interactions:
```bash
npm run test:codegen
```

### Trace Viewer
Traces are automatically captured on test failures. View them in the HTML report.

## 📦 Dependencies

- **@playwright/test**: Playwright testing framework
- **typescript**: TypeScript compiler
- **@types/node**: Node.js type definitions

## 🤝 Contributing

1. Follow the existing code structure
2. Write descriptive test names
3. Add comments for complex logic
4. Update documentation as needed

## 📄 License

MIT License - See LICENSE file for details

## 🆘 Support

For issues and questions, please contact the Paylime Testing Team.

---

**Happy Testing! 🎉**

