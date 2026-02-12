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
    print(num1, "+", num2, "= ", \
          add(num1, num2))
elif choice == 2:
    print(num1, "-", num2, "= ", \
          sub(num1,num2))
elif choice == 3:
    print(num1, "*",num2, "= ", \
          multiply(num1,num2))
elif choice == 4:
    print(num1, "/", num2, "= ", \
          division(num1,num2))
elif choice == 5:
    print(num1, "+", num2, ")", "/", "2", "= ", \
          average(num1,num2))
else:
    print("Invalid choice")