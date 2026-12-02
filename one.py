# UNIT 2 - PYTHON PROGRAMMING
# 1. Write a program to demonstrate conditional statements using if if-else and if-elif-else.

marks = int(input("Enter marks: "))

if marks >= 40:
    print("Pass")

if marks >= 40:
    print("Eligible")
else:
    print("Not Eligible")

if marks >= 80:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
elif marks >= 40:
    print("Grade C")
else:
    print("Fail")
