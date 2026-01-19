


# print('statement 1')
# print('statement 2')
# print('statement 3')
# # x=10
# # y=0
# # z=x/y
# # print(z)
# # numerator = int(input("Enter the numerator :"))
# # denominator = int(input("Enter the denominator :"))
# # try:
# #     quotient = numerator / denominator
# #     print("The quotient is :", quotient)
# # except ZeroDivisionError:
# #     print("Denominator cannot be zero. Please provide a non-zero denominator.")
# # print('statement 4')
# print('statement 5')


# # Value Error


# try:
#     number = int("Heloo")
# except ValueError:
#     print('Enter a valid integer')


# # type error

# try:
#     print('helloo'+12)
# except TypeError:
#     print("can only concatinate string to a string")


# # Index error

# try:
#     new_list = [1, 2, 3, 4, 5]
#     print(new_list[10])
# except IndexError:
#     print("Index out of range")

# try:
#     user_details = {
#         'name' : 'jithin',
#         'age' : 21,
#         'place' : 'trivandrum'
#     }
#     print(user_details['town'])
# except KeyError:
#     print('the key that you entered is not available in the dictionary')

# # file not found error
# try:
#     with open('fake_doc.txt', 'r') as file:
#         print(file.read())
# except FileNotFoundError:
#     print("The file that your are trying to read is not available in your system")
# finally:
#     print('This will execute always !')


# try:
#     number_1 = int(input("Enter first number :"))
#     number_2 = int(input("Enter the second number :"))
#     div = number_1 / number_2
# except ZeroDivisionError:
#     print("not divisible")
# else:
#     print(div)

# Multiple exception handling

try:
    x=1
    y=0
    z=x/y
except IndexError:
    print("error in index")
except Exception as e:
    print(e)
else:
    print(z)
