class Wallet:
    def __init__(self):
        self.balance = 0
        self.history = []

    def deposit(self, amount):
        self.balance += amount
        self.history.append(f"Deposited ₹{amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.history.append(f"Withdrew ₹{amount}")
        else:
            print("Insufficient Balance")

    def show_history(self):
        return self.history

# Example Input
w = Wallet()

w.deposit(100)
w.withdraw(30)

print(w.show_history())