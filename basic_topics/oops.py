
#OOps concept - class and object (class - is a blueprint for creating object and object is an instance of class)

# class Person:
#     name = 'jithin' 
#     age = 21

# my_object = Person()

# print(my_object.name)
# print(my_object.age)


class Sample:
    class_attribute_1 = 100
    class_attribute_2 = 'place'
    def class_methods(self):
        print("This is a class method!")

obj = Sample()

print(obj.class_attribute_1)
print(obj.class_attribute_2)
obj.class_methods()













