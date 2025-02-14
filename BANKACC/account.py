
class Account():
    def __init__(self, filepath):
        self.filepath = filepath
        with open(filepath, 'r') as file:
            self.balance = int(file.read())
    
    def withdraw(self, amount):
        self.balance = self.balance - amount
    
    def deposit(self,amount):
        self.balance = self.balance + amount

    def commit(self):
        with open(self.filepath, 'w') as file:
            file.write(str(self.balance))

account = Account("BANKACC\\balance.txt")
a = input("What do you want to do? Type w for withdraw, d for deposit, b for balance")

if a == 'w':
    wd = input("Input amount to withdraw  ")
    account.withdraw(int(wd))
    account.commit()
elif a == 'd':
    dd = input("Input amount to deposit  ")
    account.deposit(int(dd))
    account.commit()
else:
    print(account.balance)

print(account.balance)