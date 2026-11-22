from abc import ABC, abstractmethod

class Sword(ABC):
    @abstractmethod
    def hit(self): pass

class Armor(ABC):
    @abstractmethod
    def protect(self): pass

class IronSword(Sword):
    def hit(self): return "Удар железным мечом!"

class PlateArmor(Armor):
    def protect(self): return "Защита латами!"

class Staff(Sword):
    def hit(self): return "Магический посох бьет магией!"

class Robe(Armor):
    def protect(self): return "Мантия защищает от магии!"

class EquipmentFactory(ABC):
    @abstractmethod
    def create_weapon(self) -> Sword: pass
    @abstractmethod
    def create_armor(self) -> Armor: pass

class WarriorFactory(EquipmentFactory):
    def create_weapon(self): return IronSword()
    def create_armor(self): return PlateArmor()

class MageFactory(EquipmentFactory):
    def create_weapon(self): return Staff()
    def create_armor(self): return Robe()