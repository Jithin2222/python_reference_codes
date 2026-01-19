

class BankAccount:
    def __init__(self, username, pin, acc_number, acc_holder):
        self.username = username
        self.__pin = pin
        self.__acc_number = acc_number
        self._acc_holder = acc_holder

    def transaction(self):
        print(f"Your account number : {self.__acc_number}")
        print(f'For transaction use pin number : {self.__pin}, please dont share it to anyone!')

class AccountDetails(BankAccount):
    def details(self):
        print(f"Account User name : {self.username}")
        print(f"Account Holder : {self._acc_holder}")


user_acc = AccountDetails('jithin', 3214, 'ad84289h4hi24g', 'Jithin GS')
user_acc.details()
user_acc.transaction()

