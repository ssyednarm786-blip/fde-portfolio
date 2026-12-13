# Score Load Bots

## Customer problem (example scenario)
An event organizer worries scores will be wrong during a rush.

## Solution
Runs 100-500 simulated users at once and checks that no score update is lost.

    python3 main.py
    python3 -m unittest -v

**Limitations:** Threads against an in-memory scoreboard, not a real website.

## Before deploying
- What is the expected peak number of users?
- Try it on a small sample of real data, with permission, and compare with the current process.
