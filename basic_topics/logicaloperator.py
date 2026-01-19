

# Online shopping eligibility checking using logical operator

# age = int(input("Enter your age : "))
# isSubscribed = input("Are you a subscriber (yes/no) : ")
# hasCreditCard = input("Do you have a credit card (yes/no) : ")
# isEligible = age >= 18 and isSubscribed == "yes"
# isCustomer = isSubscribed == "yes" or hasCreditCard == "yes"
# print("Eligible for online shopping : ", isCustomer)

userAge = 21
isMember = False
cartTotal = 500
minCartForDiscount = 300
#checking user is a member and cart total is greater enough
eligibleForDiscount = isMember and ( cartTotal >= minCartForDiscount )
print("Eligible for member discount : ", eligibleForDiscount)

#Eligible for any discount
eligibleForAnyDiscount = isMember or ( cartTotal >= 2000 )
print("Eligible for any discount : ", eligibleForAnyDiscount)

#Not eligible for discount
notEligibleForDiscount = not isMember
print("Not eligible for discount : ", notEligibleForDiscount)

#Membership operator
#checking membership in string

# data = 'python programming'
# print('python' in data)
# print('java' in data)
# print('java' not in data)
# print('python' not in data)

#list

# languages = [ 'python', 'java', 'javascript', 'html', 50, 30.98 ]
# print('html' in languages)
# print(50 in languages)
# print(30.98 in languages)
# print('cSharp' in languages)


#set

# numbers = {
#     3,4,5,6,7,8
# }
# print( 4 in numbers)
# print(9 in numbers)
# print(9 not in numbers)

#dictionary

student = {
    "name" : "jithin",
    'age' : 21,
    'course' : 'Python',
}
print('name' in student)
print('Python' in student) #False - because key cannot be directly accessed
print('Python' in student.values())  #True - accessed using values() method
print('Address' not in student)

#Application level example for membership operator - login system


#identity operator is used to check whether two variables refer to same or different
#is , is not

a = 5
b = 5
print(a is b) #True - same object in memory for small integer
print(a is not b) #False
list1 = [ 10, 20, 30, 40, 50 ]
list2 = [ 10, 20, 30, 40, 50 ]
print(list1 is list2)  #False - different object even if values are same
print(list1 is not list2)  #True - List1 and List2 are different objects
list3 = list1
print(list1 is list3)  #True
print(list1 == list2)  #True - checking values