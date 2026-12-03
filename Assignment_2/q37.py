# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 37
# Description: Write a program to count the number of digits in a given integer.

num = int(input("Enter an integer: "))
temp = abs(num)
count = 0

if temp == 0:
    count = 1
else:
    while temp > 0:
        count += 1
        temp //= 10

print(f"Number of digits in {num}: {count}")
