# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 38
# Description: Write a program to calculate the sum of digits of a given number.

num = int(input("Enter an integer: "))
temp = abs(num)
sum_of_digits = 0

while temp > 0:
    digit = temp % 10
    sum_of_digits += digit
    temp //= 10

print(f"Sum of digits of {num} is: {sum_of_digits}")
