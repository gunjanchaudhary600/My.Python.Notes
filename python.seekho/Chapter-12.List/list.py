# List in python:
# syntax: list_name = [element1, element2, element3,....]

# List of strings
colors = ["red", "green", "blue"]

# List of integers
numbers = [1, 2, 3, 4, 5]

# Mixed data types
mixed = [1, "hello", 3.14, True]

# Nasted list
nasted = [1,[2,3],[4,5,6],7]

# Accessing list elements - indexing

fruits = [10,20,30,40,50,60,70,80,90,100]
# Index    0  1  2  3  4  5  6  7  8  9
# -ve    -10 -9 -8 -7 -6 -5 -4 -3 -2 -1
# Access first element
print(fruits[0])    # output: apple
# Access 3 element
print(fruits[-3])   # output: mango
# Access 5th element
print(fruits[4])    # output: orange
# Access 5th element
print(fruits[-5])   # output: apple

# List slicing
# syntax: list_name[start:stop:step]
# start is inclusive, default is 0 
# stop is exclusive, default is -1/last index value

# Access last 3 elements
print(fruits[-3:])
print(fruits[::]) 
# Alternative value
print(fruits[::2]) # step is 2
# Reverse list
print(fruits[::-1]) # step is -1

# Modifying List
fruits = ["apple", "grapes", "mango", "cherry", "orange",]

# Changing an element
fruits[1] = "blueberry"
print(fruits) 

# Adding an element
fruits.append("grapes")
print(fruits)

# Removing an element
fruits.remove("cherry")
print(fruits) 

# Extend an element
fruits = ["apple","orange"]
more_fruits = ["cherry","mango"]    # another list
fruits.extend(more_fruits)
print(fruits)

# Insert an element
fruits =["apple","orange"]
fruits.insert(1,"blueberry")
print(fruits)

# Pop an element
num = [10,20,30,40]
popped = num.pop(2)
print(popped)   # Output: pop 2nd index value 30
print(num)
# pop with default
last = num.pop()
print(last)     # Output: pop last value by default 40
print(num)

# Clear an element
fruits =["apple","orange"]
fruits.clear() # empty list
print(fruits)

# finding index
fruits =["apple","banana","orange","cherry","banana"]
index = fruits.index("banana")
print(index)
# finding range - within a range
index = fruits.index("banana",2)
print(index) # output: 3

# count an element
fruits =["apple","orange","banana","cherry","banana"]
count = fruits.count("banana")
print(count)    # output: 2

# sort an element
num = [40,10,30,20]
num.sort()  # default sort asc order
print(num)
# sorting list in descending order
num.sort(reverse=True)
print(num)
# sorting strings in descending order
fruits = ["cherry", "apple", "banana", "pineapple"]
fruits.sort()   # default by chars asc order
print(fruits)
# sorting witha key
fruits.sort(key=len, reverse=True) # sort based on len
print(fruits)

# reverse an element
fruits = ["apple","orange","cherry"]
fruits.reverse()
print(fruits)

# copy an element
fruits =["apple","orange","banana"]
copy_fruits = fruits.copy()     # shallow copy
print(copy_fruits)

# copying list - modifying the copy does not affect the original list
copy_fruits.append("mango")
print(copy_fruits)
print(fruits)

# Join List
list1 = [1,2,3]
list2 = ['a','b']

# Using + operator
final_list = list1 + list2 
print(final_list)

# using append method
for x in list2:
    list1.append(x)
print(list1)

# #  Using extend method
# list1.extend(list2)
# print(list1)

# # List Comprehensions
# # SYNTAX: new_list = [expression for item in iterable if condition]
# # 3 main components of list comprehension
# # expression, for clause, if condition 

# # Create a list of sqaure
# squares = [x**2 for x in range(1,6)]
# print(squares)

# # filter even numbers
# even_list = [x for x in range(1,10) if x%2 == 0]
# print(even_list)

# # apply function to each element of a list
# fruits =["apple","orange","mango","grapes","pineapple"]
# print(fruits)
# print(fruits.upper())   # wrong way

# name = "gunjan"
# print(name)
# print(name.upper())
# uppercase_list = [lst.upper() for lst in fruits]
# print(uppercase_list)

# # flatten a nested list using list comp
# nested_list = [[1,2], [3,4], [5,6]]
# result = [item for sublist in nested_list for item in sublist]
# print(result)
# # first, [1,2] -> 1,2
# # second [3,4] -> 3,4
# # third  [5,6] -> 5,6

# def flatten_list(lst):
#     return[item for sublist in lst for item in sublist]
# final_list = flatten_list(nested_list)
# print(final_list)

# #  Iterating over lists
# fruits = ["apple","orange","grapes"]
# # Using for loop
# for fruit in fruits:
#     print(fruit)

# print("length of list", len(fruits))
# #  Using While loop
# index = 0
# while index < len(fruits):
#     print(fruits[index])
#     index += 1





