# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 41
# Description: Write a program to print the following pattern using nested loops: * / ** / *** / **** / *****.

# Pattern to print:
# *
# **
# ***
# ****
# *****

rows = 5
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print("*", end="")
    print()
