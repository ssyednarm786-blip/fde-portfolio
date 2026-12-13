# BDD-Style Line Activation

## Customer problem (example scenario)
A store team needs activation rules everyone can read and verify.

## Solution
Given/When/Then tests for a pretend mobile line activation service.

    python3 main.py
    python3 -m unittest -v

**Limitations:** In-memory service; uses unittest rather than a Gherkin framework.

## Before deploying
- What makes an activation fail today?
- Try it on a small sample of real data, with permission, and compare with the current process.
