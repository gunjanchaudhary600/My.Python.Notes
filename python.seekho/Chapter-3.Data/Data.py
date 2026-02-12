# data types in python
a = 1
b = 1
print(a+b)
print(type(a)) 
# checking data type: int

c = "1"
d = "1"
print(c+d)
print(type(c))
# checking data type: str

# basic data types in python:
# 1. Numeric types
a1 = 1
a2 = 1.5 # float type
print(type(a1)) # integer type
a3 = complex(2, 3) 
print(type(a3)) # complex type

# 2. Sequence types
b1 = "Gunjan"
print(type(b1)) # string type
b2 = [1,4,7,26,108,'Gunjan']
print(type(b2)) # list type
b3 = (1,4,7,26,108,'Gunjan')
print(type(b3)) # tuple type

# 3. Dictionary type
my_dict = {'name': 'Gunjan', 'age': 25, 'city': 'New york' }
print(type(my_dict)) # dictionary type

#  4. Set type
my_set = {1,4,7,26,108,'Gunjan'}
print(type(my_set))

# 5. Boolean type 
bool_1 = True
bool_2 = False
print(type(bool_1))

# 6. Binary types
byte1 = b"Hello"
print(type(byte1)) # bytes type
bytearray1 = bytearray(5)
print(type(bytearray1)) # bytearray type
memoryview1 = memoryview(bytearray(b"Hello"))
print(type(memoryview1)) # memoryview type