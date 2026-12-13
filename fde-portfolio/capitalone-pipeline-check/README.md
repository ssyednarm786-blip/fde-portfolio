# Data Pipeline Check

## Customer problem (example scenario)
A finance team needs to know no transaction is lost or counted twice.

## Solution
Pushes transactions through a producer and consumer, checking for loss and duplicates.

    python3 main.py
    python3 -m unittest -v

**Limitations:** Uses a Python queue to imitate a message stream; it does not use Kafka.

## Before deploying
- What uniquely identifies a transaction?
- Try it on a small sample of real data, with permission, and compare with the current process.
