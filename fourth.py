# Q4. ASSERT STATEMENT

marks = int(input("Enter marks: "))

try:
    assert marks >= 0 and marks <= 100
    print("Valid marks")

except AssertionError:
    print("Invalid marks")
