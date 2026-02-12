# #  input function in python
name = input("Enter your name:")
age = input("Enter you age:")

a = input()
print(a)

# #  input function always takes input as string type
print(f"Hello, {name} ! you are {age} years old.")

print(f"So next year you will be {int(age)+1} years old.")

# # input from user to add two number and print result
x = input("Enter your first number:")
y = input("Enter your second number:")
sum = (f"Sum of {x} and {y} is {int(x) + int(y)}")

# HW: Write a program to input student name and marks of 3 subjects. Calculate to total marks and print the result. 
# Also calculate and print the percentage of the student.
student_name = input("Enter student name:")
marks1 = input("Enter marks of subject 1:")
marks2 = input("Enter marks of subject 2:")
marks3 = input("Enter marks of subject 3:")
total_Marks = int(marks1) + int(marks2) + int(marks3)
percentage = (total_Marks / 300) * 100
print(f"Total marks of {student_name} is {total_Marks} and percentage is {percentage} %")
