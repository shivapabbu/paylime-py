# Tests Directory

This directory contains all test files for the Paylime Testing Framework.

## Test File Naming Convention

- Use descriptive names ending with `.spec.ts`
- Example: `login.spec.ts`, `checkout.spec.ts`, `user-profile.spec.ts`

## Test Structure

Each test file should follow this structure:

```typescript
import { test, expect } from '@playwright/test';

test.describe('Feature Name', () => {
  test.beforeEach(async ({ page }) => {
    // Setup code that runs before each test
  });

  test('should perform specific action', async ({ page }) => {
    // Test implementation
  });

  test.afterEach(async ({ page }) => {
    // Cleanup code that runs after each test
  });
});
```

## Test Organization

- **example.spec.ts**: Basic examples and templates
- **browser-navigation.spec.ts**: Browser navigation and URL opening tests
- Create additional test files for specific features/modules

## Best Practices

1. **One feature per file**: Group related tests in the same file
2. **Descriptive names**: Test names should clearly describe what they test
3. **Setup/Teardown**: Use `beforeEach` and `afterEach` for common setup
4. **Isolation**: Each test should be independent
5. **Assertions**: Always include meaningful assertions

## Running Specific Tests

```bash
# Run a specific test file
npx playwright test tests/example.spec.ts

# Run tests matching a pattern
npx playwright test -g "should open browser"

# Run tests in a specific file with a tag
npx playwright test tests/example.spec.ts --grep @smoke
```

