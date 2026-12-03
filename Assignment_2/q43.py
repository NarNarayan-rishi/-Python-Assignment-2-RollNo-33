# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 43
# Description: Write a program to print a multiplication table from 1 to 10 using nested loops.

print("Multiplication Tables from 1 to 10:\n")
for i in range(1, 11):
    print(f"--- Table of {i} ---")
    for j in range(1, 11):
        print(f"{i} x {j:2d} = {i * j:2d}", end="   ")
    print("\n")
