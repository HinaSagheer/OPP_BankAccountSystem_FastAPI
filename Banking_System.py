from abc import ABC, abstractmethod


# ==========================================
# BLOCK 1: ABSTRACTION + ENCAPSULATION
# ==========================================

class BankAccount(ABC):

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    @abstractmethod
    def calculate_interest(self):
        pass


# ==========================================
# BLOCK 2: INHERITANCE + POLYMORPHISM
# ==========================================

class SavingsAccount(BankAccount):

    def calculate_interest(self):
        interest = self.get_balance() * 0.04
        self.deposit(interest)
        print("Savings Interest:", interest)


class CurrentAccount(BankAccount):

    def calculate_interest(self):
        interest = self.get_balance() * 0.01
        self.deposit(interest)
        print("Current Interest:", interest)


# ==========================================
# BLOCK 3: BANK CLASS
# ==========================================

class Bank:

    def __init__(self):
        self.accounts = {}

    def create_account(self, account_type, name, balance):

        if account_type == "savings":
            account = SavingsAccount(name, balance)

        elif account_type == "current":
            account = CurrentAccount(name, balance)

        else:
            print("Invalid Account Type")
            return None

        account_number = len(self.accounts) + 1

        self.accounts[account_number] = account

        print("Account Created!")
        print("Account Number:", account_number)

        return account_number

    def get_account(self, account_number):
        return self.accounts.get(account_number)


# ==========================================
# BLOCK 4: MAIN PROGRAM
# ==========================================

bank = Bank()

# Create accounts
ali = bank.create_account("savings", "Ali", 50000)
ahmed = bank.create_account("current", "Ahmed", 80000)


# Ali transactions
ali_account = bank.get_account(ali)

ali_account.deposit(10000)
ali_account.withdraw(5000)

print("Ali Balance:", ali_account.get_balance())

# Ali interest
ali_account.calculate_interest()


# Ahmed transactions
ahmed_account = bank.get_account(ahmed)

ahmed_account.deposit(5000)
ahmed_account.withdraw(10000)

print("Ahmed Balance:", ahmed_account.get_balance())

# Ahmed interest
ahmed_account.calculate_interest()

     

        