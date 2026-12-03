# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 45
# Description: Write a program to demonstrate the use of the break statement in a loop.

# Demonstrating break statement
# Stop the loop when number 5 is encountered
print("Loop with break (stops at 5):")
for i in range(1, 11):
    if i == 5:
        print(f"\nBreak condition reached at i = {i}! Exiting loop.")
        break
    print(i, end=" ")
print()
