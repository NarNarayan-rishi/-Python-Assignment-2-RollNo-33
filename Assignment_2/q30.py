# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 2, Question: 30
# Description: Write a program to calculate electricity charges using different slabs with nested if statements.

# Electricity slab rules:
# First 100 units: Rs. 3.00/unit
# Next 100 units (101-200): Rs. 4.50/unit
# Next 100 units (201-300): Rs. 6.00/unit
# Above 300 units: Rs. 8.00/unit

units = float(input("Enter total electricity units consumed: "))
bill = 0.0

if units <= 100:
    bill = units * 3.00
else:
    if units <= 200:
        bill = (100 * 3.00) + ((units - 100) * 4.50)
    else:
        if units <= 300:
            bill = (100 * 3.00) + (100 * 4.50) + ((units - 200) * 6.00)
        else:
            bill = (100 * 3.00) + (100 * 4.50) + (100 * 6.00) + ((units - 300) * 8.00)

print(f"Units Consumed: {units}")
print(f"Total Electricity Bill: Rs. {bill:.2f}")
