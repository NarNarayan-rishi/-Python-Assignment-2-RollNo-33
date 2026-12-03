# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 19
# Description: Write a program to demonstrate identity operators is and is not.

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print("a =", a)
print("b =", b)
print("c = a")

# Identity checks memory reference (id)
print("\na is c     :", a is c)         # True: c refers to same object as a
print("a is b     :", a is b)         # False: b has same values but different memory
print("a == b     :", a == b)         # True: values are equal
print("a is not b :", a is not b)     # True
