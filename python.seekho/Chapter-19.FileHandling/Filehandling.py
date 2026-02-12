# File Handling in Python

# syntax: file_object = opent('filename','mode')

# Modes of file:
# 'r':Read
# 'w':Write
# 'a':Append
# 'rb'/'wb':Read/Write

# Example: 
file = open('example.txt','r')

# Read from a file
# read(): Reads the entire content to the file.
# readline(): Reads one line from the file at a time.
# readlines(): Reads all lines into a list

# 1.Reading the entire file
file = open('example.txt','r')
content = file.read()
print(content)
file.close()

# 2.Reading one line at a time
file = open('example.txt','r')
content = file.readline()
print(content)
file.close()

# 3.Reading all lines into a list
file = open('example.txt','r')
content = file.readlines()
print(content)
file.close()

# Write to a file
# Write(): Writes a string to the file

# 1.Writing to a file (overwrites existing content)
file = open('example.txt','w')
file.write("Hello,World!")
file.close()

# 2.Appending to a file (add line to the end)
file = open('example.txt','a')
file.write("\nThis is an appended line")
file.close()

# close a file
# using with statement
with open('example2.txt','r') as file:
    content = file.read()
    print(content)

# working with different module files
import csv
file = open('file.csv', mode='r')
reader = csv.reader(file)