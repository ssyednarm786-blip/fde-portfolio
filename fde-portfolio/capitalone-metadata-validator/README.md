# Metadata Table Validator

## Customer problem (example scenario)
A data team finds bad table definitions only after reports break.

## Solution
Finds duplicate, missing-owner and invalid-type rows in a metadata table.

    python3 main.py
    python3 -m unittest -v

**Limitations:** Uses an in-memory SQLite table with made-up rows.

## Before deploying
- Who owns each table and fixes problems?
- Try it on a small sample of real data, with permission, and compare with the current process.
