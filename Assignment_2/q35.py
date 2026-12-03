# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 35
# Description: Write a program to print the multiplication table of a given number.

num = int(input("Enter a number to print its multiplication table: "))

print(f"--- Multiplication Table of {num} ---")
for i in range(1, 11):
    print(f"{num} x {i:2d} = {num * i}")
