
# work - class - BankAccount, owner and balance ( set default to zero) - private, 2 functionalities - deposit(>0=deposit), last check the balance


class BankAccount:
    def __init__(self, owner = 'Jithin GS', acc_number = '1df32112d6asfed'):
        self.owner = owner
        self.__balance = 0 
        self._acc_number = acc_number
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"The Money {amount} have been deposited into the account starting with {self._acc_number}")
        else:
            print(f"No money have been deposited into the account !")
    
    def balance(self):
        print(f"Current balance is : {self.__balance}")

user_acc = BankAccount()
user_acc.deposit(1000)
user_acc.balance()




