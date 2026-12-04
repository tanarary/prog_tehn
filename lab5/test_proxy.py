import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock

from lab4.proxy import HeroProxy


class TestHeroProxy(unittest.TestCase):
    """Структурный паттерн: Заместитель из лабораторной 4."""

    def test_uses_cache_and_loads_from_dependency_only_once(self):
        proxy = HeroProxy("unused.json")
        hero = {"name": "Артур", "hp": 100, "gold": 0}
        proxy.file = Mock()
        proxy.file.load.return_value = hero

        first = proxy.load("Артур")
        second = proxy.load("Артур")

        self.assertIs(first, hero)
        self.assertIs(second, first)
        proxy.file.load.assert_called_once_with("Артур")

    def test_save_is_forwarded_to_storage_and_updates_cache(self):
        proxy = HeroProxy("unused.json")
        proxy.file = Mock()
        hero = {"name": "Артур", "hp": 90, "gold": 20}

        proxy.save(hero)

        proxy.file.save.assert_called_once_with(hero)
        self.assertIs(proxy.load("Артур"), hero)
        proxy.file.load.assert_not_called()

    def test_saved_hero_can_be_loaded_by_new_proxy(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            save_path = Path(temp_dir) / "save.json"
            writer = HeroProxy(save_path)
            hero = {"name": "Артур", "hp": 90, "gold": 20}

            writer.save(hero)
            reader = HeroProxy(save_path)

            self.assertEqual(reader.load("Артур"), hero)
