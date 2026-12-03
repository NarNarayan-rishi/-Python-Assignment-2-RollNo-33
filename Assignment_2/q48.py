# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 48
# Description: Write a program to demonstrate the else clause of a for loop.

# The else block executes only if the for loop finishes normally (without encountering break)

print("Case 1: Loop completes without break:")
for i in range(1, 4):
    print(f"Processing item {i}")
else:
    print("For loop completed successfully (else block executed)!\n")

print("Case 2: Loop terminated early with break:")
for i in range(1, 4):
    if i == 2:
        print("Breaking loop at i = 2")
        break
else:
    print("This will not be printed because loop was broken.")
