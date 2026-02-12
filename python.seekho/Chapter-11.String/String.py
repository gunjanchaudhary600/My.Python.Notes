# Strings in Python
# strings- single, double and triple quotes
name = "Gunjan"     # creating a string
print(name)

print(type(name))   # checking data type

print('Hello World')
print("It's easy")

# Escape Characters - backslash with chars
print(''' "kw-doubl Quotes" ''')
print("\"kw-double Quotes\"")   # double quotes using 
print("\'kw-single Quotes\'")   # signle quotes using

# string operators in python
a = "Hello"
b = "Python"
print(a+b)      # concatenate
# print(a*b)      # multiple copies

# [] - slice, [:] - range -- scroll below

if "H" in a:    # case sensitive
    print("yess")
else:
    print("noo")

if "H" not in a:    
    print("yess")
else:
    print("noo")

print(r"Hello\nWorld")      # Raw string: suppress the escape chars

# 1. Old style formatting - % operator

name = "Madhav"
age = 16 
print("My name is %s and I'm %d" % (name, age))
# %s, %d are placeholders for the string and int

# 2. ste.format() method
name = "Gunjan"
age = 16
print("My name is {} and I'm {}".format(name,age))

# you can refrence variable by index or keyword
print("My name is {0} and I'm {1}".format(name, age))
print("My name is {1} and I'm {0}".format(name, age))

print("My name is {name} and I'm {age}".format(name="Gunjan", age="21"))

# 3. f-string
name = "Gunjan"
age = 21
print("My name is {name} and I'm {age}")
print(f"My age after 5 years will be {age + 5}")



