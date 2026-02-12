# operators in python

# arithmetic operators
a = 10
b = 3
print(a+b) # addition
print(a-b) # subtraction
print(a*b) # multiplication
print(a/b) # division
print(a//b) # floor division
print(a%b) # modulus
print(a**b) # exponentiation

# comparison operators
a = 10
b = 3
print(a == b) # equal to
print(a != b) # not equal to 
print(a > b) # greater than
print(a < b) # less than
print(a >= b) # greater than or equal to 
print(a <= b) # less than or equal to

#  logical operators
# AND: True if both operands are true
# OR: True if at least one operand is true
# Rule: True or True = True
# NOT: True if operand is false
# Rules: 1. True and True = True
#        2. True and False = False
#        3. False and False = False

x = True
y = False
print(x and y) # Logical AND
print(x or y) # Logical OR
print(not x) # Logical NOT

# assignment operators
c = 5 
c += 2 # c = c + 2
print(c)

# Identify operators - is, is not
p = [1,2,3]
q = p
r = [1,2,3]
print(p is q) # is operator
print(p is r) 
print(p is not r) # is not operator

# membership operators - in, not in
my_list = ['apple', 'banana', 'cherry']
print('banana' in my_list) # in operator
print('grapes' not in my_list) # not in operator

# bitwise operators - AND (&), OR (|), NOT (^), XOR (~), LEFT SHIFT(<<), RIGHT SHIFT(>>) etc.
m = 5 # binary: 0101
n = 3 # binary: 0011
print(m & n) # bitwise AND
print(m | n) # bitwise OR
print(m ^ n) # bitwise XOR
print(~m) # bitwise NOT
print(m << 1) # Left Shift
print(m >> 1) # Right Shift



