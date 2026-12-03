# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 25
# Description: Write a program to check whether a given year is a leap year.

year = int(input("Enter a year: "))

# A year is a leap year if divisible by 400 OR (divisible by 4 and not by 100)
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(f"{year} is a LEAP YEAR.")
else:
    print(f"{year} is NOT a leap year.")
