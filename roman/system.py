from roman.iterator import RomanIterator
from roman.reducer import normalize

class RomanIterativeSystem:
    def __init__(self, state=""):
        self.iterator = RomanIterator(state)

    def step(self):
        #1 expandir
        self.iterator.expand_once()
        #2 estabilizar
        changed = True
        while changed:
            self.iterator.state, changed = normalize(self.iterator.state)
        return self.iterator.state

    def run(self, steps):
        for _ in range(steps):
            self.step()
        return self.iterator.state