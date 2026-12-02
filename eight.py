# Q8. ENCAPSULATION AND ABSTRACTION

# ----- Encapsulation -----

class Bank:
    def __init__(self):
        self.__balance = 5000

    def show_balance(self):
        print("Balance:", self.__balance)

b = Bank()
b.show_balance()


# ----- Abstraction -----

from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Dog barks")

d = Dog()
d.sound()
