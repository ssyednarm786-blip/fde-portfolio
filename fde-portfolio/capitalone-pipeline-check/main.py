import queue, threading, time
from decimal import Decimal

def run(events):
    q, seen = queue.Queue(maxsize=100), {}
    duplicates = 0
    def produce():
        for e in events:
            q.put(e)
        q.put(None)
    start = time.perf_counter()
    producer = threading.Thread(target=produce)
    producer.start()
    while (item := q.get()) is not None:
        key, amount = item
        if key in seen:
            duplicates += 1
        else:
            seen[key] = Decimal(amount)
    producer.join()
    return {"unique": len(seen), "duplicates": duplicates,
            "total": sum(seen.values()), "seconds": time.perf_counter() - start}

if __name__ == "__main__":
    print(run([(i, "1.25") for i in range(10000)]))
