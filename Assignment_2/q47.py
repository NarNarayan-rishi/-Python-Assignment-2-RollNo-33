# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 47
# Description: Write a program to demonstrate the use of the pass statement inside a loop.

# Demonstrating pass statement
# 'pass' is a null statement used as a placeholder
print("Demonstrating pass statement:")
for i in range(1, 6):
    if i == 3:
        pass  # Code placeholder: nothing happens, execution continues
        print(f"i = {i} (pass executed, placeholder for future logic)")
    else:
        print(f"i = {i}")
