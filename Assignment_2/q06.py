# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 6
# Description: Write a program to demonstrate the difference between / and // operators.

a = 15
b = 4

# Normal division (/) returns float
res_div = a / b

# Floor division (//) returns truncated integer
res_floor = a // b

print(f"a = {a}, b = {b}")
print(f"a / b  (True Division)  = {res_div} (Type: {type(res_div).__name__})")
print(f"a // b (Floor Division) = {res_floor} (Type: {type(res_floor).__name__})")
