# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 26
# Description: Write a program to check whether a person is eligible to vote.

age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to vote! You meet the minimum voting age requirement.")
else:
    years_left = 18 - age
    print(f"Not eligible to vote. You can vote after {years_left} year(s).")
