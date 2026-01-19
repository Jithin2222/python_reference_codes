
# customexception.py

class PasswordTooShort(Exception):
    '''when the password length is too short '''
    pass 

class PasswordNoDigit(Exception):
    '''When the password does not contain any digit'''
    pass

class PasswordNoUpperCase(Exception):
    '''When the password doesn't contain an upper case'''
    pass

def check_password(password):
    if len(password) < 8:
        raise PasswordTooShort("Password must be atleast 8 character long!..")
    if not any(char.isdigit() for char in password):
        raise PasswordNoDigit("The password must contain atleast 1 number!..")
    if not any(char.isupper() for char in password):
        raise PasswordNoUpperCase("The password must contain at least one upper case!..")
    return True

try:
    user_password = input("Enter your password")
    check_password(user_password)
except PasswordTooShort as e:
    print("Error!", e)
except PasswordNoDigit as e:
    print("Error", e)
except PasswordNoUpperCase as e:
    print("Error!", e)
else:
    print("The password that you entered is correct and you have logged in successfully!...")



# Tomorrow work - 1 exception case application







