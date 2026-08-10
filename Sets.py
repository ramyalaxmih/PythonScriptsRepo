# Exercise 1: Basic Set Operations
# s={12,12,12,45,45,45,True,True,False,"Test"}
# print(len(s))
# print(s)
# s.add(54)
# print("Add",s)
# s.remove(False)
# print("Remove",s)
# s.discard(45)
# print("Discard",s)

# Exercise 2: Clear All Elements
# set1={12,12,12,45,45,45,True,True,False,"Test"}
# print(set1)
# print("Clear All:",set1.clear())

# Exercise 3: Find the Length of a Set
# set1={12,12,12,45,45,45,True,True,False,"Test"}
# print("Length of set:",len(set1))

# Exercise 4: Check if a Set is Empty
# set1={12,12,12,45,45,45,True,True,False,"Test"}
# if(len(set1)==0):
#     print("Set is Empty")
# else:
#     print("Set is Not Empty")

# Exercise 5: Union of Sets
# set1={12,12,12,45,45,45,True,True,False,"Test"}
# set2={22,45,45,45,True,False,"Test",600}
# print("Union:",set1.union(set2))

# Exercise 6: Intersection of Sets
# set1={12,12,12,45,45,45,True,True,False,"Test"}
# set2={22,45,45,45,True,False,"Test",600}
# print("Intersection:",set1.intersection(set2))

# Exercise 7: Difference of Sets
# set1={12,12,12,45,45,45,True,True,False,"Test"}
# set2={22,45,45,45,True,False,"Test",600}
# print("Difference in set1:",set1.difference(set2))
# print("Difference in set2:",set2.difference(set1))

# Exercise 8: Symmetric Difference
set1={12,12,12,45,45,45,True,True,False,"Test"}
set2={22,45,45,45,True,False,"Test",600}
print("Symmetric Difference:",set1.symmetric_difference(set2))
print("Symmetric Difference:",set2 ^ set1)

# Exercise 9: Find Max and Min
set1={12,12,12,500,45,45,45,-5}
print("Maximum:",max(set1))
print("Minimum:",min(set1))

# Exercise 10: Sum of Set Elements
set1={12,12,12,45,45,45,-1,-12}
print("Sum of Set Elements:",sum(set1))


