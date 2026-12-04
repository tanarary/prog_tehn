import tempfile
import unittest
from pathlib import Path

from lab4.proxy import HeroFile


class TestHeroFile(unittest.TestCase):
    """Проверяет реальную запись JSON и восстановление героя из файла."""

    def test_saved_hero_can_be_restored(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            save_path = Path(temp_dir) / "save.json"
            writer = HeroFile(save_path)
            hero = {"name": "Артур", "hp": 90, "gold": 20}

            writer.save(hero)
            restored = HeroFile(save_path).load("Артур")

            self.assertEqual(restored, hero)

    def test_missing_file_returns_new_hero(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            repository = HeroFile(Path(temp_dir) / "missing.json")

            self.assertEqual(
                repository.load("Артур"),
                {"name": "Артур", "hp": 100, "gold": 0},
            )
