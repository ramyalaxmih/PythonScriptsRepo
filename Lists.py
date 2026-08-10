#Perform Basic List Operations -
a=[35, 23, 45, "hi"]
print("Third element of a list is",a[2])     #Access the third element of a list
print("Total number of items in the list is",len(a))   #List Length: Print the total number of items
if len(a)==0:   ##Check if the list is empty
    print("List is Empty")
else:
    print("List is Not Empty")

#Perform List Manipulation
a=[35, 23, 45, "hi"]
a[1]=200    #Change Element: Change the second element of a list to 200 and print the updated list.
print("2nd element changed to",a)
a.append(600)   #Append Element: Add 600 o the end of a list and print the new list.
print("Appended list",a)
a.insert(2,300)    #Insert Element: Insert 300 at the third position (index 2) of a list and print the result.
print("Inserted New list",a)
a.remove(600)    #Remove Element (by value): Remove 600 from the list and print the list.
print("New list after remove by value",a)
a.pop(0)    #Remove Element (by index): Remove the element at index 0 from the list print the list.
print("New list after remove by index",a)

#Sum and Average of All Numbers in a List
a=[1,2,3,4,5]
Total=sum(a)
print("Sum is",Total)
Avg=Total/len(a)
print("Average is",Avg)

#Find Maximum and Minimum from List
a=[13,62,33,42,5]
print("Maximum value in the list is",max(a))
print("Minimum value in the list is",min(a))

#Calculate the Product of All Elements
a=[1,2,3,4,5]
Product=1
for num in a:
    Product*=num
print("Multiplication of list is",Product)

#Count Even and Odd Numbers
a=[13,62,33,42,5]
even=0
odd=0
for n in a:
    if n%2==0:
        even+=1
    else:
        odd+=1
print("List",a,"contains Even numbers =",even,"& Odd numbers =",odd)

#Reverse a List
a=[1,2,3,4,5]
Reverse=a[::-1]
print("Reversed list is",Reverse)

#Sort a List of Numbers
a=[13,62,33,42,5]
b=sorted(a)
print("Sorted list is",b)

#Create a Copy of a List
a=[1,2,3,4,5]
Cpy=a.copy()
print("Copied list is",Cpy)
app=a+Cpy
print("Total list after copy is",app)

#Combine Two Lists
a=[1,2,3,4,5]
b=[6,7,8,9,10]
Combined=a+b
print("Combined list is",Combined)

