
from abc import ABC, abstractmethod


class Greet(ABC):
    @abstractmethod
    def greeting(self):
        pass

class English(Greet):
    def greeting(self):
        return "hello!"

welcome = English()
print(welcome.greeting())

# work - payment system module
# object life cycle - 3 things
# encapsulation


