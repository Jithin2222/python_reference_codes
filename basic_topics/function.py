
# def greeting(username):
#     return f"hello {username}!"
    
# print(greeting("jithin"))

# def intro():
#     print("hello world !")
# intro()

# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))
# def add(a, b):
#     return a + b
# print(add(num1, num2))


#Postitional arguments:

# def library_details(book_id, book_name):
#     print(f"The id : {book_id}, and the name is : {book_name}")
# library_details("harry potter", 231)

#Keyword argument:

# def library_details(book_id, book_name):
#     print(f"The id : {book_id}, and the name is : {book_name}")
# library_details(book_name="harry potter",book_id=231)

# def greet(name="Guest", age=None, city="Unknown"):
#     if age:
#         print(f"Hello, {name}! You are {age} years old and from {city}.")
#     else:
#         print(f"Hello, {name} from {city}!")

# greet("Rudra", 25, "Kochi")
# greet("Anu", city="Trivandrum")  # age is not given as argument
# greet()   # default value will be assigned as given in the parameters

import numbers


# def welcome(name="jithin"):
#     print(f"welcome {name.upper()}")
# welcome()
# welcome("amal")

# def add(*numbers):
#     print("Sum of numbers", sum(numbers))
# # add(1,2,3,4,5)
# data=[1,2,3,4,5]
# add(*data)


def greet(**kwarg):
    for key, value in kwarg.items():
        print(f"hello your {key} is {value}")

datas = {"name": "jithin", "name" : "Amal"}
greet(**datas)


# def do_nothing():
#     pass
#     result = do_nothing()
#     print("Function returned:", result) #Function returned: None


