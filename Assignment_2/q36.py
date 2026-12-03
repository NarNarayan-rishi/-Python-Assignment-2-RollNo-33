# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 36
# Description: Write a program to reverse a given integer using a while loop.

num = int(input("Enter an integer: "))
temp = abs(num)
reversed_num = 0

while temp > 0:
    digit = temp % 10
    reversed_num = (reversed_num * 10) + digit
    temp //= 10

if num < 0:
    reversed_num = -reversed_num

print(f"Original number: {num}")
print(f"Reversed number: {reversed_num}")
