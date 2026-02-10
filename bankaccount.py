class Bankaccount():
    def __init__(self,acount_nbr, balance):
        self.accout_nbr=acount_nbr
        self.balance=balance
        print("welcome to bank")
    
    def deposit(self):
        amount = float(input("Enter amount to be Deposited: "))
        self.balance += amount
        print("\nAmount Deposited:", amount)
        print("total Balance",self.balance)
    
    def withdraw(self):
        amount = float(input("Enter amount to be Withdrawn: "))
        if self.balance >= amount:
            self.balance -= amount
            print("\nYou Withdrew:", amount)
        else:
            print("\nInsufficient balance")

    
account=Bankaccount(1234,1000)
account.deposit()
account.withdraw()
    

