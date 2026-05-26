from abc import ABC, abstractmethod
import random
import math


class Slime(ABC):
    base_power = 5.0

    def __init__(self, slime_id, name, size, power=base_power):
        self.slime_id = slime_id
        self.name = name
        self.size = size
        self.volatility_level = round(random.uniform(0, 10), 2)
        self.initial_power = power
        self.power = power

    @abstractmethod
    def special_ability(self):
        pass

    def calculate_power(self):

        total_power = self.initial_power
        numeric_total = 0
        string_values = []
        boolean_multiplier = 1

        for attribute, value in self.__dict__.items():
            if attribute == "power":
                continue

            if isinstance(value, (int, float)):
                numeric_total += value

            elif isinstance(value, str):
                string_score = 0
                for char in value:
                    string_score += ord(char)
                string_values.append(string_score)

            elif isinstance(value, bool):
                if value:
                    boolean_multiplier *= 2

                else:
                    boolean_multiplier *= 0.5

            elif isinstance(value, list):
                numeric_total += len(value)

            elif isinstance(value, tuple):
                numeric_total += len(value)

        total_power += numeric_total

        if len(string_values) > 0:
            average_string = sum(string_values)/len(string_values)
            total_power += average_string * math.pi

        total_power *= boolean_multiplier
        self.power = round(total_power, 2)
        return self.power

    def __str__(self):
        output = "\n----------------------------------------------"
        output += f"ID: {self.slime_id}\n"
        output += f"Name: {self.name}\n"
        output += f"Size: {self.size}\n"
        output += f"Volatility_level: {self.volatility_level}\n"
        output += f"Power:{self.power}\n"
        output += "-------------------------------------------------"
        return output


class FireSlime(Slime):
    def __init__(self, slime_id, name, size):
        super().__init__(slime_id, name, size, power=12.0)
        self.temperature = 500
        self.burning = False

    def special_ability(self):
        print(f"{self.name} uses FIRE BLAST! ")


class IceSlime(Slime):
    def __init__(self, slime_id, name, size):
        super().__init__(slime_id, name, size, power=10.0)

        self.freeze_level = 80
        self.slippery = False

    def special_ability(self):
        print(f"{self.name} freezes enemies!")


class ToxicSlime(Slime):
    def __init__(self, slime_id, name, size):
        super().__init__(slime_id, name, size, power=15.0)
        self.toxicity = 95
        self.radioactive = True

    def special_ability(self):
        print(f"{self.name} releases poison gas!")


class ElectricSlime(Slime):
    def __init__(self, slime_id, name, size):
        super().__init__(slime_id, name, size, power=14)
        self.voltage = 1000
        self.charged = True

    def special_ability(self):
        print(f"{self.name} releases electric shock ")
