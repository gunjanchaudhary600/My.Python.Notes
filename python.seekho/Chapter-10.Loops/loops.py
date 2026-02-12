# Loops in python
# While , For and Nasted:
# syntax : while condition
            # code block to excute

#  Print number from 1 to 10
count = 0
while count <10:
    print(count)
    count = count + 1

count = 0
while count <= 6:
    print(count)
    count += 1

count = 5
while count > 0:
    print(count)
    count -= 1
else:
    print("while loop ended")

# while true:
        # print("agian and again")

# check conditions to avoid infinite loop

# for loop
# syntax : for variable in sequence
            # code block to execute

language = 'Python'     # Sequence
for x in language:
    print(x)

# range(stop)
# range(start, stop, step)

for i in range(5,10,2):
    print(i)

for i in range(5):
    print(i)
else:
    print("for loop ended")

# Loop Control
# pass statement

for i in range(6):
    pass

count = 5
while count > 0:
    if count == 3:
        pass
    else:
        print(count)
        count -=1

# Break loop
for i in range(5):
    if i == 3:
        break
    print(i)

# Continue statement
for i in range(5):
    if i == 3:
        continue
    print(i)

# Nested Loop 
# Loop inside another loop

# Syntax
# outer_loop:
    # inner_loop:
        # Code block to execute - inner loop
    # Code block to execute - outer loop

# print number 1-3 for 3 times
for i in range(3):
    for num in range(1,4):
        print(num)
    print("---")

i =1 
while i < 4:
    for j in range(1,4):
        print(j)
    # print("---")
    i += 1

# print prime numbers between range of 2 to 10 using nested loop:
for num in range(2,10):
    for i in range(2,num):
        if num % i == 0:
            break
    else:
        print(num)

