import unittest

from lab3.singleton import Dice


class TestDice(unittest.TestCase):
    """Порождающий паттерн: Одиночка и генератор случайности."""

    def test_returns_same_singleton_instance(self):
        self.assertIs(Dice(), Dice())

    def test_roll_stays_inside_requested_range(self):
        dice = Dice()

        for _ in range(100):
            result = dice.roll(1, 6)
            self.assertGreaterEqual(result, 1)
            self.assertLessEqual(result, 6)

    def test_equal_bounds_return_that_value(self):
        self.assertEqual(Dice().roll(7, 7), 7)

    def test_chance_handles_zero_and_one(self):
        dice = Dice()

        self.assertFalse(dice.chance(0))
        self.assertTrue(dice.chance(1))
