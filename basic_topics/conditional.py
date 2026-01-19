
Syntax :

# if (condition) :
#     statement
# else:
#     statement

check_number = int(input("Enter the number to be check: "))
if check_number > 0 :
    print(check_number, "is positive")

Check whether the temp is hot or not

temp = int(input("Enter the temperature in your region : "))
if temp < 0 :
    print("The temperature is below zero, it may be cold or freeze")
elif temp > 0:
    if temp <= 40:
        print("The temperature is mild hot")
    else:
        print("The temperature is too hot")
else:
    print("The temperature is zero degree ")

votting eligability
password access

is_vowel = input("Enter a character : ")
if is_vowel in "aeiou":
    print(is_vowel, "is a vowel")
else:
    print(is_vowel, "is a consonant")

from itertools import count


inp_string = input("Enter the string :")
given_vowels = 'aeiou'
count=0
for i in inp_string:
    if i in given_vowels:
        count += 1
print(f"The string contains {count} vowels")
    
    


email_verify = input("Enter your email : ");
if '@gmail.com' in email_verify :
    print('is a valid email address')
else:
    print('not a vaild email address')

qns - exam pass or fail checker >= 40 pass
qns - bank transaction alert - balance < 10,000 = low balance

if elif else

age = int(input("Enter your age : "))
if age < 18:
    print('Teenager')
elif age >= 18 and age < 60:
    print('Adult')
else:
    print('Elder')

qns - grading system, ticket pricing based on age, speed limit, using multiple condition using elif else

candidate_age = int(input("Enter the age of the candidate : "))
candidate_salary = int(input("enter the candidate salary : "))
if candidate_age >= 20 and candidate_salary >= 20000:
    print("Eligible for applying loan in the bank")
elif candidate_age >= 20 or candidate_salary >= 10000:
    print("Maybe eligible for applying the loan")
else:
    print('Not eligible for applying the loan')


checking the units in months

units = int(input("Enter the units consumed"))
month = input("enter the month:  ").lower()
if units > 500 and month in ['februvary','march','april','may']:
    print("Extra charges may be applied")
elif units > 500 or month in ['january','februvary','march']:
    print('Moderate charges my be applied')
else:
    print("less charges may be applied")

Nested if

num = int(input("Enter the number : "))
if num>0:
    if num%2==0:
        print('The number is positive and even')
    else:
        print('It is a postive odd number')
else:
    print('the number is not positive')


# Online shopping cart