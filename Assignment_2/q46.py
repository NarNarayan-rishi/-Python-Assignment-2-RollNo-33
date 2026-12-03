# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 46
# Description: Write a program to print numbers from 1 to 20 while skipping multiples of 3 using continue.

# Demonstrating continue statement
print("Numbers from 1 to 20 (skipping multiples of 3):")
for i in range(1, 21):
    if i % 3 == 0:
        continue  # skip the rest of the loop body for multiples of 3
    print(i, end=" ")
print()
