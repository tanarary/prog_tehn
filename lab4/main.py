from .game import Game


def main():
    game = Game()
    name = input("Имя героя: ").strip() or "Артур"
    hero = game.load_hero(name)
    print("Тактика: 1 — обычная, 2 — агрессивная, 3 — осторожная")
    choice = input("Выбери тактику: ").strip()
    tactic = {"2": "aggressive", "3": "careful"}.get(choice, "normal")
    location = input("Локация: 1 — лес, 2 — проклятый особняк: ").strip()
    game.explore(hero, tactic, haunted=location == "2")
    print(f"{hero['name']}: HP {hero['hp']}, золото {hero['gold']}")


if __name__ == "__main__":
    main()
