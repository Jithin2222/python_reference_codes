
'''
# L - Local varribale which is accessible inside the function

def greet():
    name = "jithin"
    return print(name)
greet()

# Enclosing - which has an outer function and inner function

def outer():
    message = "hello, welcome to the world of python"
    def inner():
        nonlocal message   # nonlocal is a keyword for enclosing
        message = "Are you new to python language ?"
        return print(message)
    inner()
    print(message)
outer()

# Global - which is declared globally and are accessible from anywhere

count = 0

def global_var():
    global count    # global is a keyword for defining global variable inside the function
    count += 1
    return print(count)
global_var()

'''

# x="Global"
# def outer():
#     x="Enclosed"
#     def inner():
#         x="Local"
#         print(x)
#     inner()
#     print(x)
# outer()
# print(x)

# def local_example():
#     data="Local Variable"
#     print("Inside function :", data)
# local_example()
# print("Inside function :", data)  #error


#CHECK_PASSWORD(password), pass weak or strong checking(local var), using in and if condition, len - built in func:

def check_password(user_pass):
    character_val = ["!","@","#","$","_","1","2","3","4","5","6","7","8"]
    for i in user_pass:
        if i in character_val and len(user_pass)>7:
            print("strengthened password")
        elif i in character_val or len(user_pass)>7:
            print("Medium password")
        else:
            print("Weak")
your_pass = input("Enter your password : ")
check_password(your_pass)


# Built in funcion : 

