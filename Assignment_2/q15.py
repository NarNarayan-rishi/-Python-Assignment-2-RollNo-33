# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 15
# Description: Write a program to demonstrate bitwise AND, OR and XOR operators.

a = 12   # Binary: 1100
b = 10   # Binary: 1010

print(f"a = {a} (bin: {bin(a)})")
print(f"b = {b} (bin: {bin(b)})\n")

bitwise_and = a & b   # 1000 = 8
bitwise_or = a | b    # 1110 = 14
bitwise_xor = a ^ b   # 0110 = 6

print(f"a & b (Bitwise AND) = {bitwise_and} (bin: {bin(bitwise_and)})")
print(f"a | b (Bitwise OR)  = {bitwise_or} (bin: {bin(bitwise_or)})")
print(f"a ^ b (Bitwise XOR) = {bitwise_xor} (bin: {bin(bitwise_xor)})")
