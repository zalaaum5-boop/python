# Q7. METHOD RESOLUTION ORDER AND MAGIC METHODS

class A:
    def show(self):
        print("A class")

class B(A):
    def show(self):
        print("B class")

class C(B):
    def show(self):
        print("C class")

obj = C()

obj.show()

print("MRO:")
print(C.mro())


# Magic method example

class Student:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return "Student: " + self.name

s = Student("Aum")
print(s)
