# String question practice in python:

# 1. List the decimal places to 2 digits using.format method and print result, for the variable pi = 3.1415926535.
pi = 3.1415926535
result = ("{:.2f}".format(pi))
print(result)

# 2. Extract character from index 2 to 8 with a step of 2:Give my_string="Python Course", slice character from index 2 to 8, skipping every other char.
my_string = "Python Course"
# Index =    0123456789101112
result = my_string[2:8:2]
print(result)

# 3. Slice to get only the middle character(s): for my_string ="Gunjan", use slicing to extract the middle character(s).
my_string = "Gunjan"
# Index =    012345
middle = (my_string[2:4])
print(middle)

# 4. Remove the first 3 and last 3 characters: Given my_string ="Regression Analysis", remove the first 3 and last 3 characters.
my_string = "Regression Analysis"
#  Index =   0123456789101112131415161718
#  Index =   12345678910111213141516171819 -ve 
first_char = (my_string[3:19])
last_char = (my_string[0:16])
char = (my_string[3:-3])
print(first_char,last_char,char)

# 5. Get the substring that starts 4 characters from the end to the last character: For my_string = "Classification", slice the string starting from the 4th character from the end to the character.
my_string = "Classification"
# Index =    012345678910111213
last_4char = (my_string[-4:])
print(last_4char)

# 6. How to Reverse a string using python string method?
my_string = "Classification"
# Reverse method
reverse = (my_string[::-1])
print(reverse)

# 7. Write a python function to check if a string is a palindrome using string method.
def is_palindrome(text):
    reversed_text = text[::-1]
    if text == reversed_text:
        return True
    else:
        return False
    
print(is_palindrome("madam"))
print(is_palindrome("python"))

# 8. Difference between find() and index() in python?
text = "Python Programming"
print(text.find("Pro"))
print(text.find("Java"))

text = "Python Programming"
print(text.index("Pro"))
print(text.index("Java"))  # Error

# 9. Efficient String Concatenation method: Why is using join() often more efficient than using concatenation in a loop? 

# for loop
words = "Hello"
result = ""
for word in words:
    result = result + word
    print(result)

# Join()
words = ["Python", " ", "is", " ", "awesome"]

result = ("--".join(words))
print(result)

