class BankAccount:
    def __init__(self, account_holder, initial_balance):
        self.account_holder = account_holder 
        self.__balance = initial_balance

    def deposite(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ${amount}. New balance: ${self.__balance}")
        else:
            print("Invaild deposit amount. ")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew ${amount}. New balance: ${self.__balance}")
        else:
            print("Insufficient funds or invalid amount. ")

    def get_balance(self):
        return self.__balance
    
    def __secret_bank_check(self):
        print("Performing internal audit... All good")

my_account = BankAccount("Manha", 1000)

print(my_account.account_holder)

#print(my_account.__balance)

print(f"Current balance: ${my_account.get_balance()}")

my_account.deposite(500)

#my_account.__secret_bank_check()

my_account.__balance = 100000000
print(my_account.get_balance())
            