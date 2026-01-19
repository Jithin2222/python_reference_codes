
# 1 - Write a function that takes two numbers and an operator(+,-,*,/) and performs the corressponding operation
# number1=int(input("Enter the first number : "))
# number2=int(input("Enter the second number : "))
# operators = input("Enter the operator(+, -, *, /): ")
# def calculation(n1, n2, operator):
#     if operator == "+":
#         return n1+n2
#     elif operator == "-":
#         return n1-n2
#     elif operator == "*":
#         return n1*n2
#     elif operator == "/":
#         return n1/n2
#     else:
#         return print("Invalid operator")
# print(calculation(number1, number2, operators))


# 2 - Create a function calculate_discount(price, discount_percent) that returns the final price after the discount
# total_price = int(input("Enter the price : "))
# discount = 30
# def calculate_discount(price, discount_percent):
#     return price - (price * discount_percent / 100)  
# final_price = calculate_discount(total_price, discount)
# print(f"The price after discount : {final_price}")


# 3 - Define a function is_palindrome(word) that returns True if the given word is a palindrome.
# def is_palindrome(w):
#     if w == w[::-1]:
#         return print(f"the word {w} is palindrome")
#     else:
#         return print('Its not a palidrome')
# is_palindrome(input("Enter a word : "))


# 4 - Write a function count_vowels(string) that counts and returns the number of vowels in a string.
# def count_vowels(string):
#     vowels = 'aeiou'
#     count = 0
#     for char in string:
#         if char in vowels:
#             count += 1
#     print(f"The given string '{string}' contains a total of {count} vowels")
#     return count
# count_vowels(input("Enter the string : "))


# 5 - Define a function that accepts a list and returns a new list with only even numbers.

def even_list(list_of_num=[1,2,3,4,5,6,7,8]):
    even_nums=[]
    for num in list_of_num:
        if num % 2 == 0:
            even_nums.append(num)
    if even_nums:
        return even_nums
    else:
        return "There are no even numbers"
print(even_list())

# 6 - Create a function power(base, exponent=2) that returns base raised to the exponent (use default parameter).


# 7 - Write a function factorial(n) using recursion and parameter passing.


# 8 - Define a function sum_of_range(start, end) that returns the sum of all integers between start and end (inclusive).

# 9 - Write a function check_prime(number) that checks whether the number is prime or not.

# 10 - Write a function that accepts a list of names and prints each name in uppercase.
