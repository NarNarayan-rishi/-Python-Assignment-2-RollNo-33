# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 10
# Description: Write a program to calculate the sum of the digits of a two-digit number.

num = int(input("Enter a two-digit number: "))

# Extracting digits
tens_digit = num // 10
ones_digit = num % 10

digit_sum = tens_digit + ones_digit

print(f"Tens digit: {tens_digit}, Ones digit: {ones_digit}")
print(f"Sum of digits of {num}: {digit_sum}")
