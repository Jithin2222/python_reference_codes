


class Users:
    def login(self, username):
        print(f"{username} logged in successfully!✅")

class VerifiedUsers(Users):
    def verification(self, username):
        print(f"User {username} Verified successfully! ✔")
    def badge(self, username, vbadge):
        print(f"the user {username} has unlocked the {vbadge}")

class PremiumUsers(VerifiedUsers):
    def premuim(self, username, feature):
        print(f"{username} is a premium user! and {feature} available")

user_verify = PremiumUsers()
user_verify.premuim('jithin', '2TB Storage space')
user_verify.login('jithin')
user_verify.verification('jithin')
user_verify.badge('jithin','V-Badge')


# work -  vehicle -> car -> electric car







