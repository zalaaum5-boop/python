# Q1. DIFFERENT TYPES OF ERRORS AND EXCEPTIONS

# SyntaxError example:
# print("Hello"       # Missing closing bracket

try:
    x = int("abc")
except ValueError:
    print("ValueError occurred")

try:
    a = 10 / 0
except ZeroDivisionError:
    print("ZeroDivisionError occurred")

try:
    numbers = [10, 20]
    print(numbers[5])
except IndexError:
    print("IndexError occurred")
