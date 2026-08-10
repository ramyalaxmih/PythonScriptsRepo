# def greet(name):
#     return "Hello " + name
# print(greet("Alice"))

# Ex 1.	Write a Program to define a function for sum, difference, multiplication and division
# def sum(a,b):
#     return a+b
# print("Addition:",sum(5,3))
#
# def sub(a,b):
#     return a-b
# print("Subtraction:",sub(5,3))
#
# def mul(a,b):
#     return a*b
# print("Multiplication:",mul(5,3))
#
# def div(a,b):
#     return a/b
# print("Division:",div(6,3))

# Ex 2.	Write a Program to print the even number from a range by defining functions
# def even(a,b):
#     for a in range(a,b):
#         if a%2==0:
#             print(a)
# even(1,9)

# Ex 3.	Write a Python function to find the maximum of three numbers.
# def max_num(a,b,c):
#     print("Maximum of 3 nos.:")
#     if (a>b) & (a>c):
#         print(a)
#     elif(b>c) & (b>a):
#         print(b)
#     else:
#         print(c)
#
# max_num(55,200,45)

# Ex 4.	Write a Python function to sum all the numbers in a list.
# def sum_list(numbers):
#     Total=0
#     for num in numbers:
#         Total+=num
#     print("Total is:",Total)
# sum_list([1,2,3,4,5])

# Ex 5.	Write a Python function to multiply all the numbers in a list.
# def mult_list(numbers):
#     Total=1
#     for num in numbers:
#         Total*=num
#     print("Total multiplied value is",Total)
# mult_list([1,2,3])

# Ex 6.	Write a Python function to calculate the factorial of a number (a non-negative integer).
# The function accepts the number as an argument.


# Ex 7.	Write a Python program to print the even numbers from a given list.
# def even_num(numbers):
#     print("Given list is",numbers)
#     print("Even numbers are:")
#     for num in numbers:
#         if num%2==0:
#             print(num,end=" ")
#         else:
#             pass
# even_num([1,2,4,56,45,34,4,234,23,42,34])

#Reverse the given string
def rev_str(text):
    print("Original String",text)
    unpck=text.split()
    reversedd=unpck[::-1]
    print("Reversed string is",reversedd)
rev_str("Hi My Name is Ramya")
