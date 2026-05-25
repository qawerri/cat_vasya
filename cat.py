"""
Файл, содержащий 3 класса и описания их структуры:  
~ Unit (ABC) - абстрактный класс, содержащий все характеристики и абстрактные методы;
~ Character - наследующий класс от Unit реализующий calculate_max_health, calculate_damage и calculate_defense 
с помощью проверки атрибута character_class;
~ Spell (ABC) - абстрактный класс с названием, уроном и стоимостью маны, и хотя бы три конкретных заклинания.
"""


from abc import ABC, abstractmethod

class Unit(ABC):
    """Абстрактный базовый класс для всех юнитов (персонажей и монстров)."""
    class Unit(ABC):
    def __init__(self, strength, dexterity, constitution, wisdom, intelligence, charisma):
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.wisdom = wisdom
        self.intelligence = intelligence
        self.charisma = charisma

    @abstractmethod
    def calculate_max_health(self) -> int:
        """Вычисляет и возвращает максимальное здоровье юнита."""
        pass

    @abstractmethod
    def calculate_damage(self) -> int:
        """Вычисляет и возвращает базовый урон юнита."""
        pass

    @abstractmethod
    def calculate_defense(self) -> int:
        """Вычисляет и возвращает показатель защиты юнита."""
        pass