class Hero:
    def __init__(self):
        self.name = None
        self.hero_class = None
        self.weapon = None
        self.armor = None

    def __str__(self):
        return f"Герой: {self.name}, Класс: {self.hero_class}, Оружие: {self.weapon}, Броня: {self.armor}"

class HeroBuilder:
    def __init__(self):
        self.hero = Hero()

    def set_name(self, name):
        self.hero.name = name
        return self

    def set_class(self, hero_class):
        self.hero.hero_class = hero_class
        return self

    def set_weapon(self, weapon):
        self.hero.weapon = weapon
        return self

    def set_armor(self, armor):
        self.hero.armor = armor
        return self

    def build(self):
        return self.hero