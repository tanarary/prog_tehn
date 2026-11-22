from abc import ABC, abstractmethod

class Enemy(ABC):
    @abstractmethod
    def attack(self):
        pass

class Goblin(Enemy):
    def attack(self):
        return "Гоблин бьет дубиной!"

class Dragon(Enemy):
    def attack(self):
        return "Дракон дышит огнем!"

class Location(ABC):
    @abstractmethod
    def create_enemy(self) -> Enemy:
        pass

    def fight(self):
        enemy = self.create_enemy()
        print(enemy.attack())

class Forest(Location):
    def create_enemy(self):
        return Goblin()

class Lair(Location):
    def create_enemy(self):
        return Dragon()