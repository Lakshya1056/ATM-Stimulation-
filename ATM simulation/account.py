class Account:
    def __init__(self):
        self.balance = 1000
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append(f"Deposited ₹{amount}")

    def withdraw(self, amount):
        self.balance -= amount
        self.transactions.append(f"Withdrew ₹{amount}")