class Account:
    def account_type(self):
        return "Account"


class SavingsAccount(Account):
    def __init__(self):
        self.interest_rate = 5

    def account_type(self):
        return "Savings Tier"


class CurrentAccount(Account):
    def __init__(self):
        self.overdraft_limit = 10000

    def account_type(self):
        return "Current Tier"


# Example Input
s = SavingsAccount()
c = CurrentAccount()

print(s.account_type(), "and", c.account_type())