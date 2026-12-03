# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 3
# Description: Write a program to calculate the remainder without using the modulus operator.

dividend = 29
divisor = 4

# Remainder = Dividend - (Divisor * Quotient)
quotient = dividend // divisor
remainder = dividend - (divisor * quotient)

print(f"Dividend: {dividend}, Divisor: {divisor}")
print(f"Calculated Remainder (without %): {remainder}")
print(f"Verification using %: {dividend % divisor}")
