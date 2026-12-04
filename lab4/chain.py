class DamageHandler:
    def __init__(self, next_handler=None):
        self.next_handler = next_handler

    def handle(self, damage):
        if self.next_handler:
            return self.next_handler.handle(damage)
        return damage


class Armor(DamageHandler):
    def handle(self, damage):
        return super().handle(int(damage * 0.7))


class Shield(DamageHandler):
    def handle(self, damage):
        return super().handle(max(0, damage - 5))
