# Q1. CREATE AND IMPORT A USER-DEFINED MODULE

import mymodule

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", mymodule.add(a, b))
print("Multiplication:", mymodule.multiply(a, b))
