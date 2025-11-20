# Utils Directory

This directory contains utility functions and helper classes used across tests.

## Files

### browser-helper.ts

The `BrowserHelper` class provides reusable browser operations:

- **Navigation**: Navigate to URLs with retry logic
- **Page Loading**: Wait for pages to fully load
- **Screenshots**: Take timestamped screenshots
- **Element Operations**: Check visibility, wait for elements
- **Page Information**: Get URL, title, and other page metadata

#### Usage Example

```typescript
import { BrowserHelper } from '../utils/browser-helper';

test('example', async ({ page }) => {
  const helper = new BrowserHelper(page);
  await helper.navigateToUrl('https://example.com');
  await helper.takeScreenshot('my-test');
});
```

### test-config.ts

Centralized configuration for the test framework:

- **URLs**: Environment-specific base URLs
- **Timeouts**: Default timeout values
- **Test Data**: Common test data and paths
- **Browser Settings**: Viewport, user agent, etc.

#### Usage Example

```typescript
import { TestConfig, getBaseUrl } from '../utils/test-config';

const url = getBaseUrl();
const timeout = TestConfig.timeouts.navigation;
```

## Adding New Utilities

When adding new utility files:

1. Follow the existing naming convention (`*-helper.ts` or `*-config.ts`)
2. Export classes or functions for reusability
3. Add JSDoc comments for documentation
4. Update this README with usage examples

## Best Practices

1. **Single Responsibility**: Each utility should have a clear purpose
2. **Reusability**: Write utilities that can be used across multiple tests
3. **Error Handling**: Include proper error handling and logging
4. **Type Safety**: Use TypeScript types for better code safety
5. **Documentation**: Add comments explaining complex logic

