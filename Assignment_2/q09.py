# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 9
# Description: Write a program to calculate the last digit of a given integer using arithmetic operators.

num = int(input("Enter an integer: "))

# Modulo 10 gives the last digit
last_digit = abs(num) % 10

print(f"The last digit of {num} is: {last_digit}")
