class Activation:
    def __init__(self):
        self.active = {}

    def activate(self, number, sim):
        if not (sim.isdigit() and len(sim) == 19):
            raise ValueError("invalid SIM")
        if number in self.active:
            raise ValueError("already active")
        self.active[number] = sim
        return "ACTIVE"

if __name__ == "__main__":
    print(Activation().activate("5550100", "8" * 19))
