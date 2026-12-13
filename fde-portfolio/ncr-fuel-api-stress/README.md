# Fuel Transaction Stress Test

## Customer problem (example scenario)
A station operator needs confidence that busy periods will not drop sales.

## Solution
Sends 1,000 simulated gas station purchases to a local HTTP API and checks every one.

    python3 main.py
    python3 -m unittest -v

**Limitations:** Local demo server with 50 concurrent workers; not a production benchmark.

## Before deploying
- What response time and failure rate are acceptable?
- Try it on a small sample of real data, with permission, and compare with the current process.
