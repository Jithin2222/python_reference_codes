
'''
def user_details():
    name = input("Enter your name : ")
    age = int(input("Enter your age : "))
    place = input("Enter your place : ")
    return name, age, place
n, a, p = user_details()  # destructuring
print(f"user Name : {n}, having age : {a}, residing in {p}")
'''

# def other_details(id, fname, lname):
#     print(f"Your id is : {id}, with first name : {fname}, and last name : {lname}")
# id_no = int(input("Enter your id no : "))
# first_name = input("Enter your first name : ")
# last_name = input("Enter your last name : ")
# other_details(id_no, first_name, last_name)

# number1 = int(input("Enter the first number :"))
# number2 = int(input("Enter the second number : "))
# def calculation(n1, n2):
#     return  n1 + n2 , n1 * n2
# addition, product = calculation(number1, number2)
# print(f"Sum = {addition}, product = {product}")

# def square(num):
#     return num*num
# input_number = int(input("Enter the number : "))
# square_number = square(input_number)
# print(f"Square of the entered number is : {square_number}")

# def display_info(name, age):
#     print(f"name : {name}, age : {age}")
# display_info("jithin", 21)

def string_length(str):
    return str
input_string = input("Enter a string : ")
length = string_length(input_string)
print(f"The length of the given string is : {length}")