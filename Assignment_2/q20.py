# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 20
# Description: Write a program to evaluate expressions and demonstrate Python operator precedence.

# Precedence demonstration: Parentheses > ** > (*, /, //, %) > (+, -) > Relational > Logical
expr1 = 10 + 2 * 3 ** 2
print("Expression: 10 + 2 * 3 ** 2")
print("Evaluation: 3**2=9 -> 2*9=18 -> 10+18=28")
print("Result:", expr1)

expr2 = (10 + 2) * 3 ** 2
print("\nExpression: (10 + 2) * 3 ** 2")
print("Evaluation: (10+2)=12 -> 3**2=9 -> 12*9=108")
print("Result:", expr2)

expr3 = 5 + 3 > 7 and 4 * 2 < 10
print("\nExpression: 5 + 3 > 7 and 4 * 2 < 10")
print("Evaluation: 8 > 7 and 8 < 10 -> True and True -> True")
print("Result:", expr3)
