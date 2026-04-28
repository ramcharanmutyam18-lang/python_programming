class bankaccount:
    def __init__ (self,name,balance):
        self.name=name
        self.balance=balance
    def deposit(self,amount):
        self.balance=self.balance+amount
    def withdraw(self,amount):
        self.balance=self.balance-amount
    def display(self):
        print(self.name,"bal is",self.bal)
acc=bankaccount("Python",10000)
acc.deposit(666)
acc.deposit(222)
acc.withdraw(333)
