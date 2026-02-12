# # Loop Question practice

# # 1. Print the while loop output in same line.
# i = 1
# while i < 5:
#     print(i, end=" ")
#     i += 1

# # 2. Print star patterns- using loops
# # Simple square pattern
# for i in range(4):
#     for j in range(4):
#         print("*",end=" ")
#     print()

# # short-cut mathod
# for i in range(4):
#     print ("*" * i)

# #  Right angle triangle (Increasing)
# for i in range(1,5):
#     for j in range(i):
#         print("*",end=" ")
#     print()

# # short-cut method
# for i in range(1,5):
#     print("*" * i)

# # Reverse Triangle (decreasing)
# for i in range(4, 0, -1):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# # short-cut method
# for i in range(4, 0, -1):
#         print("*" * i)

# # Pyramid star pattern
# n = 4
# for i in range(1, n+1):
#     print(" " *(n-i), end=" ")
#     print("*"*(2*i-1))

# short-cut method
# for i in range(1, n+1):
#     print("*" * i)

# 3. Count the number of vowels in string.
# my_string = "Hello World"
# vowels = "aeiou"
# count = 0
# for ch in my_string:
#     if ch.lower() in vowels:
#         count += 1
# print("Number of vowels: ", count)

# 4. Write a program to find the factorial of a given number.

# # for 
# num = 5
# fact = 1
# for i in range(1,num+1):
#     fact = fact * i
# print("Factorial of", num, "is", fact)

# # while 
# num = 6
# fact = 1
# i = 1
# while i <= num:
#     fact = fact * i
#     i += 1
# print(f"Factorial of", num,"is",fact)

#  5. Find the longest word in a sentence using a for loop.

# for
# sentence = "Python programming is very interesting"
# words = sentence.split()
# longest_word =""
# for word in words:
#     if len(word) > len(longest_word):
#         longest_word = word
# print("Longest word is:", longest_word)

# # while
# sentence = "Python programming is very interesting"
# words = sentence.split()
# longest_word =""
# i = 0
# while i < len(words):
#     if len(words[i]) > len(longest_word):
#         longest_word = words[i]
#     i += 1
# print("Longest word is:", longest_word)

# 6. "do while" loop in python - how to do it.
# while True:
#     num = int(input("Enter a number greater then 10:"))
#     if num > 10:
#         print(f"Valid number entered: {num}")
#         break #exit the loop when condition is satisfied
#     else:
#         print("Number is not greater then 10, Try again!")

# 7. Write a program to print first N numbers in fibonacci sequence using a while loop.
# Fibonacci sequence: Each number is equal to the sum of the preceding two numbers. Eg: 0 1 1 2 3 5 8
def fibonacci(n):
    a, b = 0, 1
    count = 0 
    while count < n:
        print(a)    # 0 1 1 2 3
        a, b = b, a + b 
        count += 1 # 0 1 2 3 4
fibonacci(20)
