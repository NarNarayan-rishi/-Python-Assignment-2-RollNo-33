# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 17
# Description: Write a program to check whether a number is even or odd using a bitwise operator.

num = int(input("Enter an integer: "))

# For any even number, the least significant bit (LSB) is 0
# For any odd number, LSB is 1
if (num & 1) == 0:
    print(f"{num} is EVEN (checked using bitwise AND: num & 1 == 0)")
else:
    print(f"{num} is ODD (checked using bitwise AND: num & 1 == 1)")
