# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 39
# Description: Write a program to check whether a number is prime using a loop.

num = int(input("Enter a positive integer: "))

if num <= 1:
    is_prime = False
else:
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

if is_prime:
    print(f"{num} is a PRIME number.")
else:
    print(f"{num} is NOT a prime number.")
