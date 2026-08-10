# class A:
#     a=15
#     def m(self):
#         print("OOPS")
# obj=A()
# print(obj.a)
# obj.m()

from pyexpat import model


# class car:
#     wheels=4
#     def __init__(self,brand,model):
#         self.brand=brand
#         self.model=model
#     def display_info(self):
#         print(f"{self.brand} {self.model} has {self.wheels} wheels.")
# R1=car("Hyundai","i20")
# R1.display_info()

class A:
    a=12
    def __init__(self,b,c):
        print(b,c)
    def m(self):
        print(self.b,self.c)
obj=A(2,6)
print(A.a)