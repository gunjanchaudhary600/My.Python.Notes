# casting in python
a = 5 # integer type
print(type(a))
b = float(a) # casting integer to float
print(b)
print(type(a))
c = str(a) # castin integer to string
print(c)
print(type(c))
d = int(b) # casting float to integer
print(d)
print(type(d))
e = complex(a) # casting integer to complex
print(e)
print(type(e))
f = list("Gunjan") # casting string to list
print(f)
print(type(f))
g = tuple(f) # casting list to tuple
print(g)
print(type(g))
h = set(g) # casting tuple into set
print(h)
print(type(h))
i = dict(name="Gunjan", age=21, city="Aligarh") # creating dictionary using dict() function 
print(i)
print(type(i))
j = bool(1) # casting integer to boolean
print(j)
print(type(j))
k = bytes("Hello", 'utf-8') # casting string to bytes
print(k)
print(type(k))
L = bytearray(k) # casting bytes to bytearray
print(L)
print(type(L))
m = memoryview(L) # casting bytearray to memoryview
print(m)
print(type(m))