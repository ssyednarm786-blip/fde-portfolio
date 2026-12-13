# Playwright Scoreboard Test

## Customer problem (example scenario)
A client wants proof the score button works before each release.

## Solution
Uses a headless browser to click a score button and verify the page updates.

    python3 main.py
    python3 -m unittest -v

**Limitations:** Tests a local demo page. Needs: pip install playwright, then playwright install chromium.

## Before deploying
- Which browser actions matter most on event day?
- Try it on a small sample of real data, with permission, and compare with the current process.
