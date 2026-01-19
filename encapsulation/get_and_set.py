
# Money Transaction 

class Account:
    def __init__(self):
        self.__balance = 50000
    def get_balance(self):
        return self.__balance
    def set_balance(self, amount):
        if self.__balance > 10000:
            self.__balance -= amount
        else:
            print("Insufficient Bank Balance")

print("----TRANSACTION HISTORY----")
bank_acc = Account()
print('Current Bank Balance : ',bank_acc.get_balance())
bank_acc.set_balance(20000)
print('current Balance after deduction : ',bank_acc.get_balance())

# work - class - BankAccount, owner and balance ( set default to zero) - private, 2 functionalities - deposit(>0=deposit), last check the balance
# Name Mangling
# accessibility of variables and methods (access modifiers in python) - public, private, protected, default - all in one program
