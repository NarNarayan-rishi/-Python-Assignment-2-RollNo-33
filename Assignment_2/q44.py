# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 44
# Description: Write a program to print all pairs of numbers from 1 to 5 using nested loops.

print("All pairs (i, j) for numbers 1 to 5:")
for i in range(1, 6):
    for j in range(1, 6):
        print(f"({i}, {j})", end=" ")
    print()
