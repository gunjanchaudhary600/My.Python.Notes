# Lambda function in python
# syntax: Lambda argument : expression

# Add two numbers using a regular function:
def add(x,y):
    return x + y
print(add(3,5))     # Output: 8

# Add two numbers using a lambda
add = lambda x,y:x+y
print(add(3,6))     # Output: 9

# Custom sorting - sort a list of tuples by the second element:
data = [(1,'b'),(3,'a'),(2,'c')]
sorted_data = sorted(data, key=lambda x: x[1])
print(sorted_data)      # Ouput: [(3,'a',1,'b',2,'c')]