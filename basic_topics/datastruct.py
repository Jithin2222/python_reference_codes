'''
# strings

new_string = "python is a programming language"
print(new_string[6])
print(new_string[-3])
# p  y  t  h  o  n     i  s     a     p  r  o  g  r  a  m  m  i  n  g      l  a  n  g  u  a  g  e
#                                                          -12 -11 -10 -9 -8 -7 -6 -5 -4 -3 -2 -1 
# 0  1  2  3  4  5  6  7  8  9  10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31

print(new_string[0:9])
print(new_string[7:])
print(new_string[:]) # full
print(new_string[::-1]) # reverse
print(new_string[:10])
print(new_string[2:10:3])

# string_two = "Boostrap"
# string_two[3] = "t"  # we can't change it because the string is immutable

first_name = "Monty"
middle_name = "-Python-flying-"
last_name = "circus"
full_name = first_name+middle_name+last_name
print(f"python derived from : {full_name}")


# new_list = ['strings','are','immutable']
# joined_list = " ".join(new_list)
# print(joined_list)

# student_age = int(input("Enter your age : "))
# print("Age : " + str(student_age))
# print(type(student_age))

'''

string_upper = "python is easy"
# print(string_upper.upper())
# print(string_upper.lower())
# print(string_upper.capitalize())
# print(string_upper.title())
# print(len(string_upper))
# print(string_upper.rfind("t"))  # returns the index value, if there is no such else element = -1, find() and rfind()
# print(string_upper.replace("easy","a language"))

employee_name = input("Enter your employee name : ")
# if len(employee_name)>0:
#     print(f"first letter : {employee_name[0]} and last letter : {employee_name[-1]}")
# else:
#     print("empty string")
vowels = 'aeiou'
count = 0
for i in employee_name:
    if i in vowels:
        count += 1
if count>0:
    print(f"The count of vowels in string is : {count}")
else:
    print("No vowels")    


# work - palindrome


