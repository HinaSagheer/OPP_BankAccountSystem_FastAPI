from fastapi import FastAPI
from Banking_System import Bank

app = FastAPI()

class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        return self.balance
    
    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            return self.balance
        else:
            return "Insufficient Balance"

class SavingsAccount(Account):
    def __init__(self, name, balance):
        super().__init__(name, balance)

class CurrentAccount(Account):
    def __init__(self, name, balance):
        super().__init__(name, balance)

accounts = {}
account_counter = 0

@app.post("/accounts")
def create_account(account_type: str, name: str, balance: float):
    global account_counter
    account_counter += 1
    
    if account_type.lower() == "savings":
        account = SavingsAccount(name, balance)
    elif account_type.lower() == "current":
        account = CurrentAccount(name, balance)
    else:
        return {"error": "Invalid Account Type"}
    
    accounts[account_counter] = account
    return {"account_number": account_counter, "name": name, "balance": balance, "type": account_type}

@app.get("/accounts/{account_number}")
def get_account(account_number: int):
    if account_number in accounts:
        acc = accounts[account_number]
        return {"account_number": account_number, "name": acc.name, "balance": acc.balance}
    else:
        return {"error": "Account Not Found"}

    
@app.post("/accounts/{account_number}/deposit")
def deposit(account_number: int, amount: float):
    if account_number in accounts:
        new_balance = accounts[account_number].deposit(amount)
        return {"account_number": account_number, "new_balance": new_balance}
    else:
        return {"error": "Account Not Found"}

@app.post("/accounts/{account_number}/withdraw")
def withdraw(account_number: int, amount: float):
    if account_number in accounts:
        result = accounts[account_number].withdraw(amount)
        return {"account_number": account_number, "result": result}
    else:
        return {"error": "Account Not Found"}