# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 28
# Description: Write a program to check whether a character is a vowel or consonant.

ch = input("Enter a single alphabet character: ").strip().lower()

if len(ch) == 1 and ch.isalpha():
    if ch in ['a', 'e', 'i', 'o', 'u']:
        print(f"'{ch}' is a VOWEL.")
    else:
        print(f"'{ch}' is a CONSONANT.")
else:
    print("Please enter a single valid English letter.")
