# Write a Python program to input student name and marks of 3 subjects. Print name & percentage in output.
# student_name = input("Enter student name")
# sub1 = input("Enter marks of subject 1:")
# sub2 = input("Enter marks of subject 2:")
# sub3 = input("Enter marks of the subject 3:")
# total_marks = int(sub1) + int(sub2) + int(sub3)
# percentage = (total_marks / 300) * 100
# print(f"student name: {student_name}")
# print(f"percentage: {percentage} %")

# Write a python program that collects multiple types of data (e.g., name, age, height, and student status) from user input, stores then in a dictionary, and the prints out the collect data?
user_data = {}
user_data['name'] = input("Enter your name:")
user_data['age'] = int(input("Enter your age:"))
user_data['height'] = float(input("Enter your Height"))
user_data['student_status'] = input("Are you a student? (yes/no):")
print(user_data)

