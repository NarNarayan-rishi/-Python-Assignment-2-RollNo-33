# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 1
# Description: Write a program to perform addition, subtraction, multiplication and division on two numbers.

# Input two numbers
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

# Arithmetic operations
add_result = a + b
sub_result = a - b
mul_result = a * b
div_result = a / b if b != 0 else "Undefined (cannot divide by zero)"

print(f"Addition: {a} + {b} = {add_result}")
print(f"Subtraction: {a} - {b} = {sub_result}")
print(f"Multiplication: {a} * {b} = {mul_result}")
print(f"Division: {a} / {b} = {div_result}")
