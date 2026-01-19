
class InstagramProfile:
    def __init__(self, username, email, password, age):

        self.username = username               #public

        self._email = email                    #protected
        self._age = age                        #protected

        self.__password = password             #privated
        self.__phone_number = '+91-6755238916' #privated
        self.__is_verified = False             #privated

        self.post_counts = 0                   #default
        self.followers_count = 0               #default
        self.following_count = 0               #default

    def public_profile(self):
        return f"User : {self.username} | Posts : {self.post_counts} | Followers : {self.followers_count} | Following : {self.following_count}"
    
    def _send_verification_email(self):
        print(f"Verification email sent to the email id {self.email}")

    def _validate_age(self):
        return self._age >= 13

    def __encrypt_password(self):
        return f"***{self.__password}***"
    
    def __verify_id(self, input_password):
        return input_password == self.__password

    def login(self, input_password):
        if self.__verify_id(input_password):
            print(f"Login Successfull! Welcome {self.username}")
            return True
        else:
            print("Login Failed !")
            return False
    
    def create_post(self, content):
        if self.__is_verified :
            self.post_counts += 1
            print(f"New Post by {self.username} : {content}")
        else:
            print("Please verify your account first!")
            self._send_verification_email()
        
    def verify_account(self, verification_code):
        if verification_code == "1234":
            self.__is_verified = True
            print("Account verified successfully!")
        else:
            print("Invalid verification code!")

print("\n-----INSTAGRAM PROFILE DETAILS-----\n")

user = InstagramProfile('Jithin Gs', 'jithin213@gmail.com', 'Pass1234##', 21)

user.login('Pass1234##')
user.verify_account('1234')
user.create_post('MY Pic')

print('-'*60)

print(user.public_profile())
print("User Name : ", user.username)
print("Post Counts : ", user.post_counts)
print("Followers : ", user.followers_count)
print("Following : ", user.following_count)







        


