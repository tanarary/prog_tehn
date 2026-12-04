from .observer import Expedition, ExpeditionLog, Achievements
from .strategy import Normal, Aggressive, Careful
from .adapter import HauntedWeapon
from .decorator import Enemy, Furious, Elite
from .facade import GameFacade
from .proxy import HeroProxy


class Game:
    """Связывает обязательные паттерны в одну игру."""

    def __init__(self):
        self.heroes = HeroProxy("save.json")
        events = Expedition()
        events.subscribe(ExpeditionLog())
        events.subscribe(Achievements())
        self.facade = GameFacade(events)

    def load_hero(self, name):
        return self.heroes.load(name)

    def explore(self, hero, tactic, haunted=False):
        strategies = {"normal": Normal(), "aggressive": Aggressive(), "careful": Careful()}
        enemy = HauntedWeapon("Эльфийский лук", 10) if haunted else Elite(Furious(Enemy()))
        self.facade.explore(hero, strategies[tactic], enemy)
        self.heroes.save(hero)
