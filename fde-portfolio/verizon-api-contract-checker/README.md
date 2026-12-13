# API Contract Checker

## Customer problem (example scenario)
A support team sees app screens break when an API response changes.

## Solution
Checks that a JSON API response has the required fields and types.

    python3 main.py
    python3 -m unittest -v

**Limitations:** Flat objects only; reads saved responses, not a live API.

## Before deploying
- Which fields does the app depend on?
- Try it on a small sample of real data, with permission, and compare with the current process.
