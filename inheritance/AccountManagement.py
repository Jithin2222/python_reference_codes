
# Hierarchical Inheritance Example: Bank Account Management System

class BankAccount:
    def __init__(self, account_number, account_holder, balance):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
    
    def account_info(self):
        print(f"Account Number : {self.account_number}")
        print(f"Account Holder : {self.account_holder}")
        print(f"Balance : {self.balance}")

    def deposit(self, amount):
        self.balance += amount
        print(f"${amount} deposited successfully!..")
        print(f"New Balance : ${self.balance}")



class SavingsAccount(BankAccount):
    def __init__(self, account_number, account_holder, balance, interest_rate):
        BankAccount.__init__(self, account_number, account_holder, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.balance += interest
        print(f"Interest of ${interest} added!")
        print(f"New Balance : ${self.balance}")

class CurrentAccount(BankAccount):
    def __init__(self, account_number, account_holder, balance, withdrawn_limit):
        BankAccount.__init__(self, account_number, account_holder, balance)
        self.withdrawn_limit = withdrawn_limit
    def withdraw_limit(self):
        print(f"Withdrawn limit is set to ${self.withdrawn_limit}")

class FixedDepositAccount(BankAccount):
    def __init__(self, account_number, account_holder, balance, least_amount):
        BankAccount.__init__(self, account_number, account_holder, balance)
        self.least_amount = least_amount
    def min_balance(self):
        print(f"Minimum balance required is ${self.least_amount}")
    


print("BANK ACCOUNT MANAGEMENT SYSTEM\n")
print("="*50)

print("\nSAVINGS ACCOUNT DETAILS\n")
saving_account = SavingsAccount('SA123', 'Jithin', 5000, 5)
saving_account.account_info()
saving_account.deposit(1500)
saving_account.add_interest()

print("\nCURRENT ACCOUNT DETAILS\n")
current_account = CurrentAccount('CA123', 'Jithin', 8000, 2000)
current_account.withdraw_limit()
current_account.account_info()
current_account.deposit(2500)

print("\nFIXED DEPOSIT ACCOUNT DETAILS\n")
fixed_deposit_account = FixedDepositAccount('FDA321', 'Jithin', 20000, 1000)
fixed_deposit_account.account_info()
fixed_deposit_account.deposit(5000)
fixed_deposit_account.min_balance()


