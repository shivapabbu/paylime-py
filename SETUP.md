# Setup Guide

Quick setup guide for the Paylime Testing Framework.

## Initial Setup

1. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

2. **Install Playwright browsers:**
   ```bash
   npm run install:browsers
   ```

3. **Verify installation:**
   ```bash
   npx playwright --version
   ```

## Configuration

1. **Set environment variables (optional):**
   Create a `.env` file in the root directory:
   ```env
   BASE_URL=https://your-test-url.com
   ENVIRONMENT=development
   ```

2. **Update Playwright config (if needed):**
   Edit `playwright.config.ts` to customize:
   - Base URL
   - Browser projects
   - Timeouts
   - Screenshot/video settings

## Quick Start

### 🎯 Run Interactive Tests (Selenium-like - See Browser Open!)

1. **Run interactive Boeing LCS tests (visible browser with navigation):**
   ```bash
   npm run test:interactive
   ```
   This will open the browser visibly and you'll see all navigation happening!

2. **Run Boeing tests with visible browser:**
   ```bash
   npm run test:boeing
   ```

3. **Run any test with visible browser:**
   ```bash
   npm run test:visible
   ```

### Other Test Commands

4. **Run the sample Boeing test (headless):**
   ```bash
   npx playwright test tests/boeing-india.spec.ts
   ```

5. **Run all tests:**
   ```bash
   npm test
   ```

6. **View test results:**
   ```bash
   npm run test:report
   ```

## Next Steps

- Read the main [README.md](./README.md) for detailed documentation
- Check [tests/README.md](./tests/README.md) for test writing guidelines
- Review [utils/README.md](./utils/README.md) for utility functions

## Troubleshooting

### Browsers not installed
```bash
npm run install:browsers
```

### TypeScript errors
```bash
npm install --save-dev typescript @types/node
```

### Permission issues (Linux)
```bash
npx playwright install-deps
```

