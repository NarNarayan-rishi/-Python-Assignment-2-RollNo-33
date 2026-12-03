# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 7
# Description: Write a program to calculate the result of an arithmetic expression using multiple operators.

# Expression demonstrating operator precedence
# Python evaluates: Parentheses -> Exponents -> Multiplications/Divisions -> Additions/Subtractions
a, b, c, d = 10, 5, 2, 8

result = a + b * c - (d / 2) ** c

print("Expression: a + b * c - (d / 2) ** c")
print(f"Values: a={a}, b={b}, c={c}, d={d}")
print("Calculation step-by-step:")
print("  (d / 2) = 4.0")
print("  4.0 ** c = 16.0")
print("  b * c = 10")
print("  a + 10 - 16.0 = 4.0")
print(f"Result = {result}")
