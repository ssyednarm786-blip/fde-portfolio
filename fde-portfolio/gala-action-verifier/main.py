REWARDS = {"harvest": 10, "deliver": 25}
COOLDOWN = 5

class Game:
    def __init__(self):
        self.coins, self.last = {}, {}

    def act(self, player, action, now):
        """now must come from the server clock, never from the client."""
        if action not in REWARDS:
            return False
        key = (player, action)
        if key in self.last and now - self.last[key] < COOLDOWN:
            return False
        self.last[key] = now
        self.coins[player] = self.coins.get(player, 0) + REWARDS[action]
        return True

if __name__ == "__main__":
    g = Game()
    print(g.act("p1", "harvest", 0), g.act("p1", "harvest", 1), g.coins)
