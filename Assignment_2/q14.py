# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 14
# Description: Write a program to check whether a number is divisible by both 3 and 5 using logical operators.

num = int(input("Enter an integer: "))

if (num % 3 == 0) and (num % 5 == 0):
    print(f"{num} is divisible by both 3 and 5 (divisible by 15).")
else:
    print(f"{num} is NOT divisible by both 3 and 5.")
