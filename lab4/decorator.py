class Enemy:
    def __init__(self, name="Гоблин", hp=30, damage=8, reward=20):
        self.name, self.hp, self.damage, self.reward = name, hp, damage, reward


class EnemyDecorator:
    def __init__(self, enemy):
        self.enemy = enemy

    @property
    def name(self):
        return self.enemy.name

    @property
    def hp(self):
        return self.enemy.hp

    @hp.setter
    def hp(self, value):
        self.enemy.hp = value

    @property
    def damage(self):
        return self.enemy.damage

    @property
    def reward(self):
        return self.enemy.reward


class Furious(EnemyDecorator):
    @property
    def name(self):
        return "Неистовый " + self.enemy.name

    @property
    def damage(self):
        return self.enemy.damage + 5


class Elite(EnemyDecorator):
    @property
    def name(self):
        return "Элитный " + self.enemy.name

    @property
    def reward(self):
        return self.enemy.reward * 2
