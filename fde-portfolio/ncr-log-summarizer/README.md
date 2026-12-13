# Log Error Summarizer

## Customer problem (example scenario)
A field team spends too long reading logs to find the main failure.

## Solution
Counts errors by component so the biggest problem can be fixed first.

    python3 main.py
    python3 -m unittest -v

**Limitations:** Expects lines shaped like: DATE TIME LEVEL component message.

## Before deploying
- Which components cost the customer the most when they fail?
- Try it on a small sample of real data, with permission, and compare with the current process.
