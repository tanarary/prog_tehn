class Normal:
    def attack(self, damage):
        return damage


class Aggressive:
    def attack(self, damage):
        return int(damage * 1.5)


class Careful:
    def attack(self, damage):
        return int(damage * 0.8)
