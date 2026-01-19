
# The number of vowels in a given string.
string = input("Enter a string : ")
count = 0
for vowel in string:
    if vowel in 'a,e,i,o,u':
        count=count+1
print("The Number of vowels present in the given string is : ",count)


#count of vowels using function
inp_string = input("Enter the string : ")
def count_of_vowels(string):
    vowels = 'aeiou'
    count = 0
    for i in string:
        if i in vowels:
            count += 1
    print(f"the given string contains a total of {count} vowels")
    return count
count_of_vowels(inp_string)


# Adding digits of a three digit number
inp_num = int(input("Enter the number : "))
sum_of_digits = 0
for num in str(inp_num):
    sum_of_digits += int(num)
print("The sum of digits is : ", sum_of_digits)


#calculation of BMI (FreeBodyMass)
weight =  float(input("Enter your weight :"))
height = float(input("Enter your height : "))
bmi_cal = weight / (height * height)
print("BMI calculation of yours is : ", bmi_cal)


#find out how many days, weeks, months one person have left if he/she is about to live until 90 years
current_age = int(input("Enter your age : "))
years_left = 90 - current_age
days_left = years_left * 365
weeks_left = years_left * 52
months_left = years_left * 12
print(f"You have {days_left} days, {weeks_left} weeks, and {months_left} months left until you are 90 years old.")


#factorial of a number
num = int(input("Enter the number :"))
fact = 1
for i in range(1,num+1):
    fact *= i
print("Factorial of a number is : ",fact)


#Multiplication table
num = int(input("Enter the number for its multiplication table : "))
for i in range(1,11):
    print(f"{i} * {num} = {i*num}")


# Reverse of a number using while loop
num=int(input("Enter the number : "))
rev=0
while num!=0:
    digits = num % 10
    rev = rev * 10 + digits
    num = num // 10
print("The reverse of a number is : ",rev)


#Leap year or not
year = int(input("Enter the year : "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")


#Pizza order program
size = input("Enter the size of pizza your want to order (s,m,l): ").lower()
bill = 0
if size == "s":
    bill += 100
    print("Small pizza price is 100 rs")
elif size == "m":
    bill += 200
    print("Medium sized pizza price is rs 200")
elif size == "l":
    bill += 300
    print("Large sized pizza price rs 300")
else:
    print("No such available")
add_pepperoni = input("Do you want pepperoni (y/n) : ").lower()
if add_pepperoni == "y":
    if size == 's':
        bill += 30
    else:
        bill += 50
extra_cheese = input("Do you want extra cheese (y/n): ").lower()
if extra_cheese == "y":
    bill += 20
print(f"Your final bill is {bill}")


# calculator 
inp1 = int(input("Enter the first number : "))
inp2 = int(input("Enter the second number : "))
operation = '+','-','*','/','%'
selected_operator = input("(+, -, *, /, %) : ")
def calculator(num1, num2, oper):
    if oper == '+':
        result = num1 + num2
        return result
    elif oper == '-':
        result = num1 - num2
        return result
    elif oper == '*':
        result = num1 * num2
        return result
    elif oper == '/':
        result = num1 / num2
        return result
    elif oper == '%':
        result = num1 % num2
        return result
    else:
        return print("Not a valid operator")
print(f"your have selected {selected_operator} and the result = {calculator(inp1, inp2, selected_operator)}")


#Max attempt for password checking
password = input("Enter the password: ")
max_attempt = int(input("Enter the maximum limit to re attempt : "))
attempt = 0
while attempt <= max_attempt:
    new_password = input("Re Enter your password : ")
    if new_password == password:
        print("Login successfullt")
        break
    attempt += 1
else:
    print("Login failed")


# 2 - Create a function calculate_discount(price, discount_percent) that returns the final price after the discount
total_price = int(input("Enter the price : "))
discount = 30
def calculate_discount(price, discount_percent):
    return price - (price * discount_percent / 100)  
final_price = calculate_discount(total_price, discount)
print(f"The price after discount : {final_price}")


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
