from .decorator import Enemy


class HauntedWeapon(Enemy):
    """Приводит оружие к интерфейсу противника."""

    def __init__(self, weapon_name, weapon_damage):
        super().__init__("Одержимый " + weapon_name, hp=40,
                         damage=weapon_damage, reward=35)
