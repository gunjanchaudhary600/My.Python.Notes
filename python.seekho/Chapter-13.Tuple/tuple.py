# Tuple in python:

# Types of tuple

# 1. Using paranthese ()
colors = ("red","blue","green")
print(type(colors))
numbers = (1,2,3,4,5,6,7)
mixed = (1, "Hello", 3.14, True)
nested = (1, [2,3], (4,5,6))

# 2. Without parantheses (commas-separated)
also_numbers = 1,2,3,4,5,6

# 3. Using the tuple() constructor
new_tuple = tuple(("apple", "mango","banana"))  # use double brackets
list_items = ["x","y","z"]     # creating a tuple from a list
tuple_item = tuple(list_items)  #('x','y','z')

# 4. Single-Item tuple
tuplesingle = ("only",)

# Accessing tuple elements - indexing

fruits = (10,20,30,40,50,60,70,80,90,100)
# Index    0  1  2  3  4  5  6  7  8  9
# -ve    -10 -9 -8 -7 -6 -5 -4 -3 -2 -1
# Access first element
print(fruits[0])    # output: 10
# Access 3 element
print(fruits[-3])   # output: 80
# Access 5th element
print(fruits[4])    # output: 50
# Access 5th element
print(fruits[-5])   # output: 60

# Tuple slicing
# syntax: tuple_name[start:stop:step]

# Access last 3 elements
print(fruits[-3:])  # output: 80,90,100
print(fruits[::])   # output: all tuple
# Alternative value
print(fruits[::2]) # step is 2 , output: 10,30,50,70,90
# Reverse list
print(fruits[::-1]) # step is -1

# Tuple operations
# 1. Concatenation: You can join or more tuples using the + operators
tuple1 = (1,2,3)
tuple2 = (4,5)
combined = tuple1 + tuple2
print(combined)     # Output: (1,2,3,4,5)

# 2. Repetition: You can repeat a tuple multiple times using the + operator 
tuple3 = ("Hello",) * 3
print(tuple3)   # Output: ('Hello','Hello','Hello')

# 3. Checking for an item: Use the in keyword to check if an item existes in a tuple
numbers = (10,20,30,40)
print(20 in numbers) # Output: True

# Iterating over tuple 
fruits = ("apple","banana","mango","banana","orange")
# using for loop
for fruit in fruits:
    print(fruit)

# using while loop
fruits = ("apple","banana","mango","banana","orange")
i = 0
while i < len(fruits):
    print(fruits[i])
    i += 1

# Method of tuples
# Count
fruits = ("apple","banana","mango","banana","orange")
print(fruits.count("banana"))   # Output: 2

# Index
fruits = ("apple","banana","mango","banana","orange")
print(fruits.index("mango"))    # Output: 2

# Tuple functions
# Len()
num = (3,1,4,2)
print(len(num))     # Output: 4

# sorted()
sorted_num = sorted(num)
print(sorted_num)   # Output: [1,2,3,4], when we use shorted function on tuple it becomes into list format

# sum()
print(sum(num))     # Output: 10

# min(),max()
print(min(num))     # Output: 1
print(max(num))     # Output: 4

# a. Packing is the process of puttin multiple values into a single tuple.
a = "Gunjan"
b = 21
c = "Analyst"
# d = "Fresher"
pack_tuple = a,b,c
print(pack_tuple)   # Output: ('Gunjan', 21, 'Analyst', 'Fresher')

# b. Unpacking is extracting the values from a tuple into separate
name,age,profession = pack_tuple
print(name)     # Output: Gunjan
print(age)      # Otput: 21
print(profession)   # Output: Analyst 

# how to mutate/modify tuple
tuple_numbers = (10,20,30,40)
list_numbers = list(tuple_numbers)
print(list_numbers)     # Output: [10, 20, 30, 40]
list_numbers[0] = 100
print(list_numbers)     # Output: [100, 20, 30, 40]

tuple_numbers = tuple(list_numbers)
print(tuple_numbers)    # Output: (100, 20, 30, 40)

# Tuple use case 
# Strong fixed data (Immutable Data)
# Using Tuples as key in Dictionaries
