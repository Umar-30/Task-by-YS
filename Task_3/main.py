# create class
class BankAccount:
    # create constructor
    def __init__(self, account_holder, initial_balance):
        self.account_holder = account_holder
        self.__balance = initial_balance  # private variable

    # create method for deposit
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Deposit amount must be positive")

    # create method for withdraw
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance")

    # create method for Getter
    def get_balance(self):
        return self.__balance

    # setter with validation
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
            print(f"Balance set to: {self.__balance}")
        else:
            print("Invalid balance amount!")

# create instance of the class
account = BankAccount("Shagufta", 0)

# try to access the private variable (this will fail)
try:
    print(account.__balance)
except AttributeError:
    print("Cannot access private variable __balance directly")

# use the instance methods 
account.deposit(500)
account.withdraw(200)
print(f"Current balance: {account.get_balance()}")
