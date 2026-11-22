import random

class Dice:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Dice, cls).__new__(cls)
            cls._instance._random = random.Random()
        return cls._instance

    def roll(self, min_val=1, max_val=6):
        return self._random.randint(min_val, max_val)

    def chance(self, probability):
        return self._random.random() < probability