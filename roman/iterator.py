class RomanIterator:

    def __init__(self, state=""):
        self.state = state


    def expand_once(self):
        self.state += "I"
        return self.state
