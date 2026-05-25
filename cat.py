"""
Файл, содержащий 3 класса и описания их структуры:  
~ Unit (ABC) - абстрактный класс, содержащий все характеристики и абстрактные методы;
~ Character - наследующий класс от Unit реализующий calculate_max_health, calculate_damage и calculate_defense 
с помощью проверки атрибута character_class;
~ Spell (ABC) - абстрактный класс с названием, уроном и стоимостью маны, и хотя бы три конкретных заклинания.
"""


import math
from abc import ABC, abstractmethod

class Unit(ABC):
    """Абстрактный базовый класс для всех юнитов (персонажей и монстров)."""
    def __init__(self, strength, dexterity, constitution, wisdom, intelligence, charisma):
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.wisdom = wisdom
        self.intelligence = intelligence
        self.charisma = charisma

    @abstractmethod
    def calculate_max_health(self):
        """Вычисляет и возвращает максимальное здоровье юнита."""
        pass

    @abstractmethod
    def calculate_damage(self):
        """Вычисляет и возвращает базовый урон юнита."""
        pass

    @abstractmethod
    def calculate_defense(self):
        """Вычисляет и возвращает показатель защиты юнита."""
        pass


class Character(Unit):
    """Игровой персонаж с выбором класса: воин, маг или охотник."""
    def __init__(self, strength, dexterity, constitution, wisdom, intelligence, charisma, character_class):
        if character_class != 'warrior' and character_class != 'mage' and character_class != 'hunter':
            raise ValueError("Неизвестный класс: " + character_class)
        
        # Вызываем конструктор предка
        super().__init__(strength, dexterity, constitution, wisdom, intelligence, charisma)
        
        # Сохраняем класс
        self.character_class = character_class
        
        
        # Сразу считаем и сохраняем характеристики
        self.max_health = self.calculate_max_health()
        self.current_health = self.max_health
        self.damage = self.calculate_damage()
        self.defense = self.calculate_defense()

    def calculate_max_health(self):
        """
        Считает максимальное здоровье по общей формуле.
        Формула: constitution * 10 + strength / 2
        возвращает: Максимальное здоровье (целое число)
        """
        return math.floor(self.constitution * 10 + self.strength / 2)

    def calculate_damage(self):
        """
        Считает урон в зависимости от класса персонажа.
        возвращает: Базовый урон (целое число)
        """
        if self.character_class == 'warrior':
            return math.floor(self.strength * 2.2 + self.constitution / 3)
        elif self.character_class == 'mage':
            return math.floor(self.intelligence * 2.5 + self.wisdom / 2)
        elif self.character_class == 'hunter':
            return math.floor(self.dexterity * 1.9 + self.strength / 3)
        return 0

    def calculate_defense(self):
        """
        Считает защиту в зависимости от класса персонажа.
        вовзращает: Показатель защиты (целое число)
        """
        if self.character_class == 'warrior':
            return math.floor(self.constitution * 1.8 + self.strength / 4)
        elif self.character_class == 'mage':
            return math.floor(self.wisdom * 1.3 + self.intelligence / 6)
        elif self.character_class == 'hunter':
            return math.floor(self.dexterity * 1.6 + self.constitution / 5)
        return 0