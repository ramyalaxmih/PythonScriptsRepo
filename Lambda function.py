# a=lambda x,y,z:x+y+z
# print(a(1,2,3))

# Write a Python program to sort tuples using Lambda.
# a=(1,4,2,6,3,6,3,8,1,3,52,4,2,1,45,24)
# Result=list(sorted(a,key=lambda x:x))
# print(tuple(Result))


# Write a Python program to square and cube every number in a given list of integers using Lambda
# numbers=[1,2,3]
# a=list(map(lambda x:x**2,numbers))
# print("Squared:",a)
# a=list(map(lambda x:x**3,numbers))
# print("Cubed value:",a)

# Write a Python program to count the even and odd numbers in a given list of integers using Lambda.
# numbers=[1,2,3,4,5,6,7,4646,4,5,6,56,46,6,34535]
# a=list(filter(lambda x:x%2==0,numbers))
# b=len(a)
# print("Even numbers are:",a)
# print("Even numbers count:",b)
#
# a=list(filter(lambda x:x%2!=0,numbers))
# b=len(a)
# print("Odd numbers are:",a)
# print("Odd numbers count:",b)

# Write a Python program to add two given lists using map and lambda.
list1=[1,2,3]
list2=[4,5,6]
Result=list(map(lambda x,y:x+y,list1,list2))
print("Result is",Result)

import os
print(os.getcwd())
print(os.listdir())