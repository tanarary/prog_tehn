import json
from pathlib import Path


class HeroFile:
    def __init__(self, filename):
        self.path = Path(filename)

    def load(self, name):
        if self.path.exists():
            heroes = json.loads(self.path.read_text(encoding="utf-8"))
            if name in heroes:
                return heroes[name]
        return {"name": name, "hp": 100, "gold": 0}

    def save(self, hero):
        heroes = {}
        if self.path.exists():
            heroes = json.loads(self.path.read_text(encoding="utf-8"))
        heroes[hero["name"]] = hero
        self.path.write_text(json.dumps(heroes, ensure_ascii=False, indent=2),
                             encoding="utf-8")


class HeroProxy:
    """Кэширует героев и передает сохранение файловому хранилищу."""

    def __init__(self, filename):
        self.file = HeroFile(filename)
        self.cache = {}

    def load(self, name):
        if name not in self.cache:
            self.cache[name] = self.file.load(name)
        return self.cache[name]

    def save(self, hero):
        self.cache[hero["name"]] = hero
        self.file.save(hero)
