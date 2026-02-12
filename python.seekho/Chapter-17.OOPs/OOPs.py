# OOPs in Python
# OOPs - Object Oreiented Programming

# Using OOPs - Creating student records
# __init__ method - constructor, value in initialize - fix
# self parameter - reference or connection built btw class and object - fix

# Ques: Define a student class with attributes name, grade, percentage, and team.
# Class - blueprint or template
class Student:      # student class
    def __init__ (self, name,grade,percentage):    # method
        self.name = name        # attribute
        self.grade = grade  
        self.percentage = percentage     
    
    def student_details(self):      # method
        print(f"{self.name} is in class {self.grade} with {self.percentage+2}%")

# object - instance of class
student1 = Student('Gunjan', 12, 94)
# print(student1.name,student1.grade)

student2 = Student('Sneha', 11, 96)
print(student2.name,student2.grade)

student1.student_details()
student2.student_details()

print(student1.__dict__)
print(student2.__dict__)

# Modify object propertry
print(student1.percentage)
student1.percentage = 100       # Modify
print(student1.percentage)

# Delete object property
print(student1.__dict__)
del student1.percentage         # Delete
print(student1.__dict__)

# Delete object
del(student1)
print(student1)

#  Create two teams (team1 and team2) as string variables.
class Student:      # student class
    def __init__ (self, name,grade,percentage,team):    # method
        self.name = name        # attribute
        self.grade = grade  
        self.percentage = percentage     
        self.team = team
    def student_details(self):      # method
        print(f"{self.name} is in class {self.grade} with {self.percentage}% in team {self.team}")

team1 = "A"
team2 = "B"

# object - instance of class
student1 = Student('Gunjan', 12, 94, "B")
# print(student1.name,student1.grade)

student2 = Student('Sneha', 11, 96, "A")
# print(student2.name,student2.grade)

student1.student_details()
student2.student_details()

print(student1.__dict__)
print(student2.__dict__)

# 4 features in OOPs: Abstraction, Encapsulation, Inheritance, Polymorphism

#  Abstraction: hinding unnecesary details from users through class, methods.
class Student:      # student class
    def __init__ (self, name,grade,percentage,team):    # method
        self.name = name        # attribute
        self.grade = grade  
        self.percentage = percentage     
        self.team = team
    def student_details(self):      # method
        print(f"{self.name} is in class {self.grade} with {self.percentage+2}%,in team {self.team}")    # hinding (+2), Abstraction  

team1 = "A"
team2 = "B"

# object - instance of class
student1 = Student('Gunjan', 12, 94, "B")
# print(student1.name,student1.grade)

student2 = Student('Sneha', 11, 96, "A")
# print(student2.name,student2.grade)

student1.student_details()
student2.student_details()

# Encapsulation: Restrict access to certain attributes or methods to protect data and enforce controlled access. 
# __ for private
class Student:      # student class
    def __init__ (self, name,grade,percentage):    # method
        self.name = name        # attribute
        self.grade = grade  
        self.__percentage = percentage      # double (__)underscore limits access     

    def get_percentage(self):
        return self.__percentage      
    
    def student_details(self):      # method
        print(f"{self.name} is in class {self.grade} with {self.percentage}%")     

# object - instance of class
student1 = Student('Gunjan', 12, 94)
student2 = Student('Sneha', 11, 96)

print(student1.get_percentage())

# Inheritance: allows one class (child) to reuse the prop and methods of another class (parents). 

# Parent class: BAAP
class Student:      # student class
    def __init__ (self, name,grade,percentage):    # method
        self.name = name        # attribute
        self.grade = grade  
        self.percentage = percentage     
        
    def student_details(self):      # method
        print(f"Student name is {self.name} from {self.grade} department with {self.percentage}%")  

# object - instance of class
student1 = Student('Gunjan', 12, 94)
student2 = Student('Sneha', 11, 96)

# student1.student_details()
# student2.student_details()

# Child class- BETA
class GraduteStudent(Student): 
    def __init__ (self,name,department,percentage,stream):    # GraduateStudent child class inherit prop and methods from student parent class
    # parameters from parent class and new parameters in child class
       super().__init__(name,department,percentage)      # call parent class init
       self.stream = stream     # new attribute in child class

    def student_details(self):
       super().student_details()   # Method inherit
       print(f'from {self.stream}') 

Grad_Student1 = GraduteStudent('keshav', 'Management', 96, 'Commerce')

Grad_Student1.student_details()

# Polymorphism: Allows methods in diff classes to have same name but different behaviour depending on objects.

class Student:      # student class
    def __init__ (self, name,grade,percentage):    # method
        self.name = name        # attribute
        self.grade = grade  
        self.percentage = percentage     
        
    def student_details(self):      # method
        print(f"Student name is {self.name} from {self.grade} department with {self.percentage}%")  

# object - instance of class
student1 = Student('Gunjan', 12, 94)
student2 = Student('Sneha', 11, 96)

# 
class GraduteStudent(Student): 
    def __init__ (self,name,department,percentage,stream):  
       super().__init__(name,department,percentage)   
       self.department = department   
       self.stream = stream    

    def student_details(self):
       print(f'Student name is {self.name} in department {self.department} with {self.percentage}% from {self.stream}') 


# object - Student class
student1 = Student('Gunjan', 12, 94)

# object - GraduteStudent class
Grad_Student1 = GraduteStudent('keshav', 'Management', 96, 'Commerce')

Grad_Student1.student_details()
student1.student_details()