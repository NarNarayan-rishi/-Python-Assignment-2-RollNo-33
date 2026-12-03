# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 31
# Description: Write a program to print numbers from 1 to 100 using a for loop.

print("Numbers from 1 to 100:")
for i in range(1, 101):
    print(i, end=" ")
    if i % 10 == 0:
        print()  # newline every 10 numbers for clean formatting
