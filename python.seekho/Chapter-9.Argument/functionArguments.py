# Types of arguments in python:

# 1. Required arguments (Single/Multiple arguments)

# def greetings(name):    # Name is parameter
#     print("Hello", name, "!")

# greetings("Madhav")     # Madhav is argument

# greetings()     # required an argument to run code

# def intro(student_name,student_age):
#     print("The student name is", student_name,", she is", student_age, "yrs old")

# intro("Gunjan",21)

# 2. Default argument
# def greetings(name = "World"):      # "world" is a default value 
#     print("Hello", name, "!")

# greetings()     # runs without error using default value
# greetings("Gunjan")

# 3. Keyword arguments (named argument)
# def divide(a,b):
#     return a/b

# result = divide(100,20)     # positional argument
# print(result)

# result2 = divide(b=100, a=20)   # keyword argument
# print(result2)

# 4. Arbitrary argument 
# Arbitrary positional argument (*args)
# Note: stores arguments as tuple

# def add2num(a, b):
#     return a+b

# result = add2num(70, 33)
# print(result)

# def add3num(a,b,c):
#     return a+b+c

# result = add3num(65, 88, 46)
# print(result)

# def add_numbers(*args):
#     print(type(args))
#     return sum(args)

# lol = add_numbers(1,5,8,9,35,749,1001,18474)    # Variable no. of argument
# print(lol)

# def greetings(*name):
#     for name in name:
#         print(f"Hello, {name}!")

# greetings('Madhav','Keshav','Sachin')
# print(greetings)

# Arbitrary keyword argument
#  Note: stores arguments as dictionary

def print_details(**kwargs):
    print(type(kwargs))     # dictionary type
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_details(name = "Madhav", age = 26, city = "Delhi")
