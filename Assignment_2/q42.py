# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 42
# Description: Write a program to print the following number pattern using nested loops: 1 / 12 / 123 / 1234 / 12345.

# Pattern to print:
# 1
# 12
# 123
# 1234
# 12345

rows = 5
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
