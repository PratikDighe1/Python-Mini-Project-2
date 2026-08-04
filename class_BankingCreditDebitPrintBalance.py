class Account:
    def __init__(self,bal,acc_no):
        self.balance=bal
        self.account_no=acc_no
    #Debit function
    def debit(self,amount):
        self.balance-=amount
        print("Rs.",amount,"was debited...")
        print("Total balance",self.get_balance())
    #Credit function
    def credit(self,amount):
        self.balance+=amount
        print("Rs.",amount,"was credited...")
        print("Total balance",self.get_balance())
    #Get balance
    def get_balance(self):
        return self.balance
#Body
acc1=Account(10000,12345)
print(acc1.balance)
print(acc1.account_no)
acc1.debit(1000) #10000-1000 =>9000
acc1.credit(500) #9000+500 =>9500
#printing the 9500...
    