# Sets in Python
# Characteristics: 
# Unordered: no indexing 
# Unique: values/items
# Mutable: add/remove elements
# Immutable Elements: replace/modify exiting elements
# Example: vowels = {'a','e','i','o','u'}

# Create set in Python
# 1. Using curly braces {}
my_set = {1,2,3,4,5}
print(my_set)   # Output: {1,2,3,4,5}

# 2. Using the set() constructor
my_set = ([1,2,3,4,5])
print(my_set)   # Output: {1,2,3,4,5}

empty_set = set()
print(empty_set)    # Output: set()

# Set Operations
# 1. Adding Elements
fruits = {'apple','banana','mango','grapes','grapes'}
fruits.add('cherry')
print(fruits)   # Output: {'apple','banana','mango','grapes','grapes','cherry}

# 2. Remove elements
fruits.remove('grapes')
print(fruits)      # Output: {'apple','banana','mango','cherry'}

# 3. Discard elemets 
fruits.discard('grapes')
print(fruits)      # Output: {'apple','banana','mango','cherry'}

# Set Methods

# Union: Combines elements from two sets, removing duplicates
set_a = {1,2,3}
set_b = {3,4,5}
union_set = set_a.union(set_b)
print(union_set)    # Output: {1,2,3,4,5}

# Intersection: include only elements present in both sets
set_a = {1,2,3}
set_b = {2,3,4}
intersection_set = set_a.intersection(set_b)
print(intersection_set)     # Output: {2,3}

# Difference: elements present in the first set but not in the second
set_a = {1,2,3,4}
set_b = {3,4,5}
difference_set = set_a.difference(set_b)
print(difference_set)       # Output: {1,2}

# Symmetric Difference: elements in either set, but not in both
set_a = {1,2,3}
set_b = {3,4,5}
sym_diff_set = set_a.symmetric_difference(set_b)
print(sym_diff_set)     # Output: {1,2,4,5}
# symmetric difference alternative
sdiff_set_b = set_a ^ set_b
print(sdiff_set_b)      # Output: {1,2,4,5}

# Set Iteration
# Using for loop 
numbers = {1,2,3,4,5,6}
for i in numbers:
    print(i)

# using while loop - does'nt support

# Set Comprehensions
# syntax: new_set = {expression for item in iterable if condition}
squares = {x**2 for x in range(1,6)}
print(squares)  # Output: {1,4,9,16,25}

# Set common use cases
# Removing Duplicates, Membership testing, Set operations, Data analysis
# example: Removing duplicates values in list
numbers = [1,2,3,4,4,5,6,7,7]
unique_values = set(numbers)
print(unique_values)    # Output: {1, 2, 3, 4, 5, 6, 7}
