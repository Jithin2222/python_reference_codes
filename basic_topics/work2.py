

# WORK 2

registered_user = ['arya', 'priya', 'rahul', 'nisha']

user_name = input('Please enter your user Name : ')

access_granted = user_name in registered_user
print("Is registered? : ", access_granted)

access_denied = user_name not in registered_user
print("Is the user is not registered ? : ", access_denied)

if access_granted == True :
    print("Welcome "+user_name)
else:
    print("Access Denied. Please register first")
