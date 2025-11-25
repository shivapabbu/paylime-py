# Quick Start - Selenium-like Testing (Python)

## 🚀 See the Browser Open and Navigate!

This framework is configured to work like Selenium - you can see the browser open and watch all navigation happen in real-time.

## Run Interactive Tests (Recommended)

```bash
# Run interactive tests - browser will open and you'll see everything!
pytest tests/test_boeing_lcs_interactive.py --headed

# Note: --headed flag makes browser visible. Without it, browser runs headless.
# By default, pytest.ini is configured to run with --headed (visible browser)
```

This command will:
- ✅ Open Chrome browser visibly
- ✅ Navigate to https://lcs-dev.web.boeing.com/
- ✅ Show all interactions (scrolling, clicking, etc.)
- ✅ Run with 500ms delay between actions so you can see what's happening

## What You'll See

When you run `pytest tests/test_boeing_lcs_interactive.py --headed`, you'll see:

1. **Browser Opens** - Chrome window appears
2. **URL Navigation** - Browser navigates to the Boeing LCS Dev website
3. **Page Loading** - You'll see the page load
4. **Interactions** - Scrolling, hovering, clicking (if applicable)
5. **Console Output** - Step-by-step progress in terminal

## Installation (First Time)

```bash
# Install Python dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install
```

## Other Useful Commands

```bash
# Run Boeing tests with visible browser
pytest tests/test_boeing_india.py --headed

# Run all tests with visible browser
pytest --headed

# Run with slower speed (1000ms delay) - see everything clearly
SLOW_MO=1000 pytest --headed

# Run in debug mode (step through tests)
pytest --pdb --headed

# Run specific test
pytest tests/test_boeing_lcs_interactive.py::TestBoeingLCSInteractive::test_open_browser_and_navigate_to_boeing_lcs_dev_website --headed
```

## Configuration

The framework is configured to:
- Run in **headed mode** (visible browser) when using `--headed` flag
- Add **500ms delay** between actions (configurable via `SLOW_MO` env var)
- Take **screenshots** automatically
- Show **console logs** for each step

## Troubleshooting

If browser doesn't open:
```bash
# Make sure browsers are installed
playwright install

# Run with explicit headed flag
pytest tests/test_boeing_lcs_interactive.py --headed
```

If you get import errors:
```bash
# Make sure you're in the project directory
cd /path/to/paylime-test

# Install dependencies
pip install -r requirements.txt
```

## Next Steps

- Check `tests/test_boeing_lcs_interactive.py` to see example tests
- Modify tests to add your own navigation steps
- Use `playwright codegen https://lcs-dev.web.boeing.com/` to record your own tests

---

**Happy Testing! 🎉**
