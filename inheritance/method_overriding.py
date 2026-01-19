
# method overriding

class Parent:
    def __init__(self):
        self.value = "Parent class shown"

    def show(self):
        print(self.value)

class Child(Parent):
    def __init__(self):
        super().__init__()
        self.value = "Child class shown"

    def show(self):
        print(self.value)

Child_obj = Child()
# Parent_obj = Parent()
# Parent_obj.show()
Child_obj.show()


class Parent:
    def show(self):
        print("Parent")
    
class Child(Parent):
    def show(self):
        super().show()
        print("child")

child_object = Child()
child_object.show()





