# 1. Leap year: Write a simple program to determine if a given year is a leap year using user input.
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a Leap year.")
else:
    print(f"{year} is not a Leap year.")
# Explanation: A year is a leap year if it is divisible by 4, but not divisible by 100, unless it is also divisible by 400.

# 2. Login Authentication using conditional statement. Assume you have a predefined username and password.
predefined_username = "gunjanchaudharyy"
predefined_password = "gunjan2004"
username = input("Enter username: ")
password = input("Enter password: ")
if username == predefined_username:
    if password == predefined_password:
        print("Login successful!")
    else:
        print("Incorrect password.")
else:
    print("Login failed! Incorrect username or password.")

# admission eligiblity: A university has the following eligiblity criteria for admission:
# Marks in Mathematics >= 65
# Marks in Physics >= 55
# Marks in chemistry >= 50 
# Total in all three subjects >= 180 OR Total in Mathematics and Physics >= 140
# Write a program that takes marks in three subjects as input and prints whether the student is eligible for admission.
print("Enter PCM marks out of 100") # choise 
maths_marks = int(input("Enter marks in Mathematics: "))
physics_marks = int(input("Entermarks in Physics: "))
chemistry_marks = int(input("Enter marks in Chemistry: "))
total_marks = maths_marks + physics_marks + chemistry_marks
if (maths_marks >= 65 and physics_marks >= 55 and chemistry_marks >= 50) and (total_marks >= 180 or (maths_marks + physics_marks) >= 140):
    print("The student is eligible for admission.")
else:
    print("The student is not eligible for admission.")
