# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 27
# Description: Write a program to assign grades based on student marks using if-elif-else.

marks = float(input("Enter student marks (0-100): "))

if marks >= 90 and marks <= 100:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 50:
    grade = "D"
elif marks >= 0:
    grade = "F (Fail)"
else:
    grade = "Invalid Marks"

print(f"Marks: {marks} | Assigned Grade: {grade}")
