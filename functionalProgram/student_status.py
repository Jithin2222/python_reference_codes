
class Student:
    def __init__(self, name):
            self.name = name
            self.status = lambda marks: "Pass" if marks > 40 else "Fail"

student1 = Student("Alice")
student2 = Student("Bob")
marks1 = 45
print(f"{student1.name} has {student1.status(marks1)}")
print(f"{student2.name} has {student2.status(35)}")






