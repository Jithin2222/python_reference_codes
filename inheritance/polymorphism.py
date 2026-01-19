
# POLYMORPHISM -  Polymorphism = "Many Forms", Think of it like this: The same action can be performed in different ways depending on the object.
# - method overloading and method overriding
# simple rule of polymorphism - "Same function name but different forms" - Same method name, Different objects, Different behaviors

# Builtin Polymorphism

# print(len("python"))
# list1 = [1,2,3,4,5,6,2,3,2]
# print(len(list1 ))

# User defined Polymorphism

class Facebook:
    def login(self, userid, password, username = "ashok"):
        print(f"UserId : {userid}")
        print(f"User Name : {username}")
        print(f"Password : {password}")

login_credential = Facebook()
login_credential.login('FDA123421Dx245', 1234532, 'jithin')


# class Calculator:
#     def calculation(self, *args):
#         return sum(args)

# cal = Calculator()
# print("CALCULATOR")
# print('-'*50)
# print(cal.calculation(1,2,7))
# print(cal.calculation(1,2,7,10))
# print(cal.calculation(1,2,7,10,50))


# class Student:
#     def code(self):
#         print("Student is coding in python!")

# class Teacher:
#     def code(self):
#         print("Teacher is coding in java!")

# def start_coding(person):
#     person.code()

# stud = Student()
# teach = Teacher()

# start_coding(stud)
# start_coding(teach)


# work - facebook, intagram using polymorphism (giving default args also)


# do the dunder methods in operator overloading like __sum__() etc









