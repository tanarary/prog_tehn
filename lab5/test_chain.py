import unittest

from lab4.chain import Armor, Shield


class TestDamageChain(unittest.TestCase):
    """Поведенческий паттерн: Цепочка обязанностей из лабораторной 4."""

    def test_damage_passes_through_armor_and_shield(self):
        chain = Armor(Shield())

        result = chain.handle(20)

        # Броня оставляет 70% (14), затем щит поглощает 5 (остается 9).
        self.assertEqual(result, 9)

    def test_damage_cannot_become_negative(self):
        chain = Armor(Shield())

        self.assertEqual(chain.handle(5), 0)
