# Metadata Item Lookup

## Customer problem (example scenario)
A content team wastes time searching spreadsheets for items.

## Solution
Finds game items in a spreadsheet export without searching by hand.

    python3 main.py
    python3 -m unittest -v

**Limitations:** Reads CSV only and matches on item name.

## Before deploying
- Which columns do people search by?
- Try it on a small sample of real data, with permission, and compare with the current process.
