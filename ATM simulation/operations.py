from account import Account

account = Account()

def check_balance():
    return account.balance

def deposit_money(amount):
    if amount > 0:
        account.deposit(amount)
        return "Deposit successful!"
    return "Invalid amount!"

def withdraw_money(amount):
    if amount <= account.balance:
        account.withdraw(amount)
        return "Withdrawal successful!"
    return "Insufficient balance!"

def get_statement():
    return account.transactions