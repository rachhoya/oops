class Bank:
    def __init__(self,balance):
        self.balance=balance
    def withdraw(self,amount):
        if self.balance-amount>=0:
            self.balance-=amount
            print("amount withdrawed successfully")
        else:
            print("insufficient balance")
    def deposit(self,amount):
        self.balance+=amount
        print("amount deposited successsfully")
    def show_balance(self):
        print("current balance:", self.balance)
b1=Bank(300)
b1.deposit(500)
b1.show_balance()
b1.withdraw(400)
b1.show_balance()