# Functions in Python

# Creating a simle function without parameters
def greet():
    print("Hello! Welcome to Python Fucntions.")
greet() # Calling the function (use function)

#  Create a function to add two numbers
def add_2numbers(a , b): # parameters
    result = a + b
    print("The sum is:", result)
add_2numbers(5,3) # arguments

add_2numbers(a=10 , b= 30)

# Create a function add three numbers 
def add_3numbers(x, y, z): # parameters
    result = x + y + z 
    print("The sum of three numbers is: ", result)
add_3numbers(1,2,3) # arguments

add_3numbers(z=10, y=20, x=25)

# Create a function with return the result
def multiply(a, b): # parameters
    return a * b # after return function terminates
product = multiply(4, 5) # arguments
print("The product is:", product)

#  Function to convert celsius to fahrenheit with return value
def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit
temp_in_fahrenheit = celsius_to_fahrenheit(25)
print((temp_in_fahrenheit), "With return: ", type(temp_in_fahrenheit)) # output will be float type 

# Function to conervet celsius to kelvin without return value
def celsius_to_kelvin(celsius):
    kelvin = celsius + 273.15
    print("Temperature in kelvin:", kelvin)
temp = celsius_to_kelvin(25)
print("without return value temp: ", type(temp)) # output will be NoneType 

# The pass statement
def myfunction(): 
    pass # Code to be updated later

print("Hey guys!")

# HW: Write a python program to create a calculator that can perform at least five different mathematical operations such as addition, subtraction, multiplication, division, and average.Ensure that the program is user-friendly, prompting for input and displaying the result clearly.

# Functions for operations
def add(num1, num2):
    return num1 + num2
def sub(num1, num2):
    return num1 - num2
def multiply(num1, num2):
    return num1 * num2
def division(num1, num2):
    if num2 == 0:
        return "Error: Cannot divide by zero!"
    return num1 / num2
def average(num1, num2):
    return (num1 + num2)/2

# user input
print("Simple Calculator")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Average")

# Operation selection
choice = int(input("Enter number from 1,2,3,4,5: "))

num1 = int(input("Enter first number: "))
num2 = int(input("Enter sencond number: "))

# Print the result
if choice == 1:
    print("Result:", add(num1, num2))
elif choice == 2:
    print("Result:",sub(num1,num2))
elif choice == 3:
    print("Result:",multiply(num1,num2))
elif choice == 4:
    print("Result:",division(num1,num2))
elif choice == 5:
    print("Result:",average(num1,num2))
else:
    print("Invalid choice")
