# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 32
# Description: Write a program to print all even numbers between 1 and 100.

print("Even numbers between 1 and 100:")
for i in range(2, 101, 2):
    print(i, end=" ")
    if i % 20 == 0:
        print()
