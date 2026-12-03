# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 16
# Description: Write a program to demonstrate left-shift and right-shift operators.

num = 8    # Binary: 0000 1000

# Left shift by 2 (num * 2^2 = num * 4)
left_shift = num << 2

# Right shift by 2 (num // 2^2 = num // 4)
right_shift = num >> 2

print(f"Original number: {num} (bin: {bin(num)})")
print(f"Left shift (num << 2):  {left_shift} (bin: {bin(left_shift)})")
print(f"Right shift (num >> 2): {right_shift} (bin: {bin(right_shift)})")
