# Conditional Statements in python

# if statement
a = 10
b = 5
if a > b: # if statement works when the condition is true 
    print("a is greater than b") 

age = int(input("Enter your age: "))
if age >= 18:
    print("ypu are eligible to vote,")

#  if-else statement
marks = int(input("Enter a marks: "))
if marks >=35:
    print("You have passes the exam.")
else: # else statement works when the if condition is false
    print("You have failed the exam.")

# if-elif-else statement
num = int(input("Enter a number: "))
if num > 0:
    print("The number is positive.")
elif num == 0: # elif statement checks another condition if the previous if condition is false 
    print("The number is zero.")
else:
    print("The number is negative.")

# nested if statement
# An is statement inside another if statement is called nested if statement 
# multiple conditions that depend on each other
number = int(input("Enter a number: "))
if number >= 0:
    if number == 0:
        print("The number is zero.")
    else:
        print("The number is positive.")
else:
    print("The number is negative.")

num = 10
if num > 0: # First check if the number is positive
    if num % 2 == 0:
        print("The number is positive and even.")
    else:
        print("The number is positive and odd.")
else: # The number is not positive 
    if num == 0:
        print("The number is zero.")
    else: 
        print("The number is negative.")

# shorthand if-else statement (ternary operator)
age = int(input("Enter your age: "))
message = "Eligible to vote." if age >= 18 else "Not eligible to vote."
print(message)

Conditionl statement
what is expected output and reason?
value = None
if value:
    print("Value is True")
else:
    print("Value is False")
    # Output: Value is False
# Explanation: In python, the following values are considered false in a boolean context:

# Write a simple program to detemine if a given year is a leap year using user input.
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
