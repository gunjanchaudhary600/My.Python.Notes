# String Indexing in python
my_name = "GUNJAN"
# Index =  012345
print(my_name[0])   # 1st character of str
print(my_name[1])   # 2nd character of str
print(my_name[2])   # 3rd character of str
print(my_name[3])   # 4th character of str
print(my_name[4])   # 5th character of str
print(my_name[5])   # 6th character of str

name2 =   "Hello World"
# Index =  012345678910
# Index = 1110987654321
print(name2[-11])   # first char from -ve string
print(name2[2])
print(name2[10])
print(name2[-5])
print(name2[5])     # blank space is also a char

# String Slicing (subset)
#  syntax : string(start:end:step)
my_name = "GUNJAN"
# Index =  012345
# Index =  654321 (-ve)
print(my_name[0:3])
print(my_name[0:3:1])
print(my_name[-2:])
print(my_name[-3:])
print(my_name[::])      # All char
print(my_name[::-1])    # reverse the string

# String method
word = "Hello, Gunjan"

# 1. len()
print(len(word))

# 2. upper
print(word.upper())

# 3. lower
print(word.lower())

# 4. count()
print(word.count('G'))

# 5. find()
print(word.find('e')) 

# 6. split()
print(word.split(','))
print(word.split())

# 7. Replace()
print(word.replace("Hello","Hey"))

# 8. title()
print(word.title())

# 9. strip
print(word.strip())

# 10. Join 
print("-".join(word))