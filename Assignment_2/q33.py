# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 33
# Description: Write a program to calculate the sum of the first N natural numbers.

n = int(input("Enter value of N: "))

total_sum = 0
for i in range(1, n + 1):
    total_sum += i

print(f"Sum of first {n} natural numbers is: {total_sum}")
print(f"Verified using formula n*(n+1)//2: {(n * (n + 1)) // 2}")
