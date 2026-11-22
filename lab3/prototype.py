import copy

class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage
        self.enchantments = []

    def add_enchantment(self, enchantment):
        self.enchantments.append(enchantment)

    def clone(self):
        return copy.deepcopy(self)

    def __str__(self):
        ench = f" [{', '.join(self.enchantments)}]" if self.enchantments else ""
        return f"{self.name}{ench} (Урон: {self.damage})"