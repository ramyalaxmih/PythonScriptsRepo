# class A:
#     def m(self):
#         print("Method A")
# class B(A):
#     def m(self):
#         print("Overriden method")
# obj=B()
# obj.m()
from abc import abstractmethod


# class CAT():
#     def speak(self):
#         print("Meow")
# class DOG():
#     def speak(self):
#         print("Woof")
# animals=[CAT(),DOG()]
#
# for animal in animals:
#     animal.speak()

#Abstraction
from abc import ABC,abstractmethod
class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        print("Woof")
dog=Dog()
dog.speak()
