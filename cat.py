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
        self.spells: list[Spell] = []
        self.mana: int = 0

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


    def add_spell(self, spell: Spell) -> None:
        """
        Добавляет заклинание в список известных.
        """
        self.spells.append(spell)

    def cast_spell(self, index: int) -> int:
        """
        Применяет заклинание по индексу.
        возвращает: Нанесённый урон
        raises IndexError: Если индекс вне диапазона
        raises ValueError: Если не хватает маны
        """
        if index < 0 or index >= len(self.spells):
            raise IndexError("Заклинание с таким индексом не найдено")
        
        spell = self.spells[index]
        
        if self.mana < spell.mana_cost:
            raise ValueError("Недостаточно маны для применения заклинания")
        
        self.mana -= spell.mana_cost
        return spell.cast()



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
        
        self.mana = self.calculate_max_mana()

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

        
        def calculate_max_mana(self) -> int:
            """
            Считает максимальную ману в зависимости от класса персонажа.
            Формулы:
                - Воин: intelligence + strength / 2
                - Маг: intelligence * 3 + wisdom
                - Охотник: dexterity * 1.5 + wisdom / 2
            :return: Максимальная мана (целое число)
            """
            if self.character_class == 'warrior':
                return math.floor(self.intelligence + self.strength / 2)
            elif self.character_class == 'mage':
                return math.floor(self.intelligence * 3 + self.wisdom)
            elif self.character_class == 'hunter':
                return math.floor(self.dexterity * 1.5 + self.wisdom / 2)
            return 0


    class Spell(ABC):
        """Абстрактный базовый класс для всех заклинаний."""

        def __init__(self, name: str, damage: int, mana_cost: int):
            self.name = name
            self.damage = damage
            self.mana_cost = mana_cost

        @abstractmethod
        def cast(self) -> int:
            """Применяет заклинание и возвращает урон."""
            pass


    class Fireball(Spell):
        """Заклинание 'Огненный шар'."""

        def __init__(self):
            """Создаёт огненный шар: 35 урона, 15 маны."""
            super().__init__("Fireball", 35, 15)

        def cast(self):
            """Возвращает урон огненного шара."""
            return self.damage


    class IceLance(Spell):
        """Заклинание 'Ледяное копьё'."""

        def __init__(self):
            """Создаёт ледяное копьё: 25 урона, 10 маны."""
            super().__init__("IceLance", 25, 10)

        def cast(self):
            """Возвращает урон ледяного копья."""
            return self.damage


    class LightningBolt(Spell):
        """Заклинание 'Молния'."""

        def __init__(self):
            """Создаёт молнию: 40 урона, 20 маны."""
            super().__init__("LightningBolt", 40, 20)

        def cast(self):
            """Возвращает урон молнии."""
            return self.damage
