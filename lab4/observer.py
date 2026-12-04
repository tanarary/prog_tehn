class Expedition:
    def __init__(self):
        self.observers = []

    def subscribe(self, observer):
        self.observers.append(observer)

    def notify(self, event, hero_name):
        for observer in self.observers:
            observer.update(event, hero_name)


class ExpeditionLog:
    def update(self, event, hero_name):
        print(f"Запись в журнале: {hero_name} — {event}")


class Achievements:
    def __init__(self):
        self.unlocked = set()

    def update(self, event, hero_name):
        if event == "победа" and "Первая победа" not in self.unlocked:
            self.unlocked.add("Первая победа")
            print(f"{hero_name} получил достижение: Первая победа")
