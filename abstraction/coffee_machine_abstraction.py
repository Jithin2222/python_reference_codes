
from abc import ABC, abstractmethod

class CoffeeMachine(ABC):
    @abstractmethod
    def brew_cofee(self):
        pass
    @abstractmethod
    def add_milk(self):
        pass
    @abstractmethod
    def add_sugar(self, spoons):
        pass
    def display_message(self, message):
        print(f"☕{message}")

class BasicCoffeeMachine(CoffeeMachine):
    def brew_cofee(self):
        self._heat_water()
        self._grind_beans()
        self._extract_coffee()
        self.display_message("Coffee brewed successfully!")

    def add_milk(self):
        self._steam_milk()
        self.display_message('Milk added and steamed!')

    def add_sugar(self, spoons):
        self.display_message(f"Added {spoons} spoons of sugar")

    def _heat_water(self):
        print("Heating water to 95°C...")
    
    def _grind_beans(self):
        print("Grinding coffee beans...")
    
    def _extract_coffee(self):
        print("Extracting coffee...")
    
    def _steam_milk(self):
        print("Steaming milk...")

def make_my_coffee():
    machine = BasicCoffeeMachine()
    machine.brew_cofee()
    machine.add_milk()
    machine.add_sugar(2)
    print("Your coffee is ready! Enjoy!")

print('===COFFEE MACHINE ABSTRACTION===')
make_my_coffee()
    


