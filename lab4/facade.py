from .chain import Armor, Shield


class GameFacade:
    """Управляет боем и прячет его детали от остальной игры."""

    def __init__(self, events):
        self.events = events
        self.damage_handlers = Armor(Shield())

    def explore(self, hero, strategy, enemy):
        print(f"{hero['name']} встретил врага: {enemy.name}")
        round_number = 0

        while enemy.hp > 0 and hero["hp"] > 0:
            round_number += 1

            hero_damage = strategy.attack(12)
            enemy.hp -= hero_damage
            print(f"[раунд {round_number}] Герой наносит {hero_damage} урона")

            if enemy.hp <= 0:
                hero["gold"] += enemy.reward
                print("Победа!")
                self.events.notify("победа", hero["name"])
                break

            damage = self.damage_handlers.handle(enemy.damage)
            hero["hp"] -= damage
            print(
                f"[раунд {round_number}] Враг наносит {damage} урона; "
                f"у героя осталось {hero['hp']} HP"
            )

        if hero["hp"] <= 0:
            print("Герой проиграл бой.")