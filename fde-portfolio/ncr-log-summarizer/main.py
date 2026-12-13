import sys
from collections import Counter

def summarize(lines):
    errors = Counter()
    for line in lines:
        parts = line.split(maxsplit=4)
        if len(parts) >= 4 and parts[2] == "ERROR":
            errors[parts[3]] += 1
    return errors.most_common()

if __name__ == "__main__":
    with open(sys.argv[1] if len(sys.argv) > 1 else "sample.log") as f:
        for name, count in summarize(f):
            print(name, count)
