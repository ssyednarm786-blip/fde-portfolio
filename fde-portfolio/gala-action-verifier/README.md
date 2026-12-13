# Server-Side Action Verifier

## Customer problem (example scenario)
A game studio is seeing players tamper with rewards.

## Solution
The server decides rewards and rejects actions that a tampered client might send.

    python3 main.py
    python3 -m unittest -v

**Limitations:** Core logic only; no login, network layer or database.

## Before deploying
- Which actions are being abused, and how do we know?
- Try it on a small sample of real data, with permission, and compare with the current process.
