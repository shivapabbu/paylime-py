# Quick Start - Selenium-like Testing

## 🚀 See the Browser Open and Navigate!

This framework is configured to work like Selenium - you can see the browser open and watch all navigation happen in real-time.

## Run Interactive Tests (Recommended)

```bash
# Run interactive tests - browser will open and you'll see everything!
npm run test:interactive
```

This command will:
- ✅ Open Chrome browser visibly
- ✅ Navigate to https://lcs-dev.web.boeing.com/
- ✅ Show all interactions (scrolling, clicking, etc.)
- ✅ Run with 500ms delay between actions so you can see what's happening

## What You'll See

When you run `npm run test:interactive`, you'll see:

1. **Browser Opens** - Chrome window appears
2. **URL Navigation** - Browser navigates to the Boeing LCS Dev website
3. **Page Loading** - You'll see the page load
4. **Interactions** - Scrolling, hovering, clicking (if applicable)
5. **Console Output** - Step-by-step progress in terminal

## Other Useful Commands

```bash
# Run Boeing tests with visible browser
npm run test:boeing

# Run any test with visible browser
npm run test:visible

# Run with slower speed (1000ms delay) - see everything clearly
HEADLESS=false SLOW_MO=1000 npm run test:interactive

# Run in debug mode (step through tests)
npm run test:debug
```

## Configuration

The framework is configured to:
- Run in **headed mode** (visible browser) by default
- Add **500ms delay** between actions (configurable via `SLOW_MO` env var)
- Take **screenshots** automatically
- Show **console logs** for each step

## Troubleshooting

If browser doesn't open:
```bash
# Make sure browsers are installed
npm run install:browsers

# Run with explicit headed flag
npx playwright test tests/boeing-lcs-interactive.spec.ts --headed
```

## Next Steps

- Check `tests/boeing-lcs-interactive.spec.ts` to see example tests
- Modify tests to add your own navigation steps
- Use `npm run test:codegen` to record your own tests

---

**Happy Testing! 🎉**

