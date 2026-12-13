import csv, sys

def find(path, text):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [r for r in csv.DictReader(f) if text.strip().lower() in r["name"].lower()]

if __name__ == "__main__":
    for row in find("sample.csv", sys.argv[1] if len(sys.argv) > 1 else "seed"):
        print(row)
