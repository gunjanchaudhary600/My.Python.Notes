# Dictionary in python
# Characterstics: ordered
                # Changeable
                # Do not allow duplicates

# Example: Simple dict with 3 key-value pairs
students = {
    1: "Class-X",
    "name": "Gunjan",
    "age": 21
}
print(students)

# Create dictionary in Python
# syntax: {"key1":"value1","key2":"value2","key3":"value3",...}

# Methods: 
# 1. curly braces{}
cohort = {'course': 'Python', 'instructor': 'Rishabh Mishra', 'level': 'Basic'}
print(cohort)
print(type(cohort))

# Empty dictionary
empty_dict = {}

# Dictionary with data
me = {
    "course": "Python",
    "instructor": "Rishabh Mishra",
    "level": "Basic"
}
print(me)   # Output: {'course': 'Python', 'instructor': 'Rishabh Mishra', 'level': 'Basic'}

# 2. Using dict() constructor
person = dict(name="Gunjan",age=21,city="Mathura")
print(person)   # Output: {'name': 'Gunjan', 'age': 21, 'city': 'Mathura'}

# 3. Using a list of tuple
student = dict([("name","Gunjan"),("age", 21),("class","Middle")])
print(student)      # Output: {'name': 'Gunjan', 'age': 21, 'class': 'Middle'}

# Access Dictionary values
student = {
    1:"class-X",
    "name":"Gunjan",
    "age": "21"
}
print(student)

# .keys()
student = dict([("name","Gunjan"),("age", 21),("class","Middle")]) 
print(student.keys())    # All keys

# .values()
print(student.values())     # All values

# .items()
print(student.items())   # All key-values paris

# .get()
print(student.get("name"))      # Safe access

# Dictionary - Add, Modify & remove items
# use assign-operator '='
# 1. Adding a new key-value pair
student["email"] = "gunjanchaudhary600@gmail.com"
print(student)      # Output: {'name': 'Gunjan', 'age': 21, 'class': 'Middle', 'email': 'gunjanchaudhary600@gmail.com'}

# 2. Modify an existing value
student["age"] = 20
print(student)      # Output: {'name': 'Gunjan', 'age': 20, 'class': 'Middle', 'email': 'gunjanchaudhary600@gmail.com'}

# Use del or .pop()
# 1. Remove with del
del student["age"]
del student["email"]
print(student)      # Output: {'name': 'Gunjan', 'class': 'Middle'}

# 2. Remove with .pop
email = student.pop("email")
print(email)    # Ouput: gunjanchaudhary600@gmail.com

# Dictionary iteratins
# Loop through keys
for keys in student:
    print(keys)

# Loop through values
for value in student:
    print(student[value])

# Loop through values: using values() method
for value in student.values():
    print(value)

# Loop though both keys and values
for keys , values in student.items():
    print(keys, values)

#  Nasted Dictionary
students = {
    "student1": {
        "name": "Gunjan",
        "age": 21,
        "level": "basic"
    },
    "student2": {
        "name": "Sneha",
        "age" : 21,
        "level": "Pro"
    }
}
# print(students)
print(students["student2"]["name"])

# Dictionary Comorehension
# syntax: new_dict = {key_exp: value_exp for item in iterable if condition}

# example: Creating a dict with sqaure numbers
square = {x: x*x for x in range(1,6)}
print(square)       # Output: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

