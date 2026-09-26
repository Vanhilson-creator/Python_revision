class Account:
    def __init__(self, owner, balance, currency):   
        self.owner = owner
        self.balance = balance
        self.currency = currency                     

    def deposit(self, amount):
        self.balance += amount                       

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")              
        else:
            self.balance -= amount                   

    def __str__(self):
        return f"IRIDIUM663 | Balance: {self.balance} {self.currency}"


account = Account("Asamoah", 10000, "USD")
print(account)           # before anything

account.deposit(500)
print(account)           # after deposit

account.withdraw(200)
print(account)           # after withdrawal

account.withdraw(50000)  # triggers insufficient funds