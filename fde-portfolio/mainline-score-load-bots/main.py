import threading
from concurrent.futures import ThreadPoolExecutor

class Scoreboard:
    def __init__(self):
        self.total, self.lock = 0, threading.Lock()

    def add(self, points):
        with self.lock:
            self.total += points

def run(bots=100, actions=50):
    board = Scoreboard()
    def bot(_):
        for _ in range(actions):
            board.add(1)
    with ThreadPoolExecutor(max_workers=50) as pool:
        list(pool.map(bot, range(bots)))
    return board.total

if __name__ == "__main__":
    print(f"expected={500 * 50} actual={run(500)}")
