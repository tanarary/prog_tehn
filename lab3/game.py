from singleton import Dice
from prototype import Weapon
from builder import HeroBuilder
from factory_method import Forest, Lair
from abstract_factory import WarriorFactory, MageFactory

def main():
    print("=== 1. Одиночка (Singleton) ===")
    dice1 = Dice()
    dice2 = Dice()
    print(f"dice1 это dice2? -> {dice1 is dice2}")
    print(f"Бросок кости: {dice1.roll(1, 6)}")

    print("\n=== 2. Прототип (Prototype) ===")
    base_sword = Weapon("Железный меч", 10)
    magic_sword = base_sword.clone()
    magic_sword.name = "Огненный меч"
    magic_sword.add_enchantment("Огненное")
    print(f"Оригинал: {base_sword}")
    print(f"Копия:    {magic_sword}")

    print("\n=== 3. Строитель (Builder) ===")
    hero = (HeroBuilder()
            .set_name("Артур")
            .set_class("Воин")
            .set_weapon("Меч")
            .set_armor("Кольчуга")
            .build())
    print(hero)

    print("\n=== 4. Фабричный метод (Factory Method) ===")
    print("Идем в лес:")
    forest = Forest()
    forest.fight()
    print("Идем в логово:")
    lair = Lair()
    lair.fight()

    print("\n=== 5. Абстрактная фабрика (Abstract Factory) ===")
    print("Создаем экипировку для Воина:")
    warrior_factory = WarriorFactory()
    print(warrior_factory.create_weapon().hit())
    print(warrior_factory.create_armor().protect())
    
    print("Создаем экипировку для Мага:")
    mage_factory = MageFactory()
    print(mage_factory.create_weapon().hit())
    print(mage_factory.create_armor().protect())

if __name__ == "__main__":
    main()