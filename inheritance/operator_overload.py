

# class Numbers:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __add__(self, other):
#         return Numbers(self.x + other.x, self.y + other.y)

#     def __repr__(self):
#         return f"Numbers({self.x}, {self.y})"


# v1 = Numbers(1, 3)
# v2 = Numbers(4, 6)

# print(v1 + v2)

# Operator overloading

class Student:
    def __init__(self, marks):
        self.marks = marks

    def __add__(self, others):
        return self.marks + others.marks

    def __sub__(self, others):
        return self.marks - others.marks
    
    def __mul__(self, others):
        return self.marks * others.marks
    
    def __truediv__(self, others):
        return self.marks / others.marks
    
s1 = Student(23)
s2 = Student(43)

print("Marks (Add) : ", s1+s2)
print("Marks (Sub) : ", s2-s1)
print("Marks (Mul) : ", s2*s1)
print("Marks (Div) : ", s2/s1)

# class var and instance variable  - work











