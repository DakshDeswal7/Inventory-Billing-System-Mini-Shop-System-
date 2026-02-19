class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount

        else:
            print("Insufficient Balance")

    def display_balance(self):
        print("Balance:", self.balance)


class SavingsAccount(BankAccount):
    def __init__(self, account_holder, balance, interest_rate):
        super().__init__(account_holder, balance)
        self.intrest_rate = interest_rate

    def add_intrest(self):
        intrest = self.balance * self.intrest_rate
        self.balance = self.balance + intrest


account = SavingsAccount("Daksh", 1000, 0.05)

account.deposit(500)
account.withdraw(300)
account.add_intrest()
account.display_balance()