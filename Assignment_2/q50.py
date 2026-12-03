# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 50
# Description: Write a program to print the following pattern using nested loops: ***** / **** / *** / ** / *.

# Inverted Star Pattern:
# *****
# ****
# ***
# **
# *

rows = 5
for i in range(rows, 0, -1):
    for j in range(1, i + 1):
        print("*", end="")
    print()
