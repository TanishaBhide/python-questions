class Account:
    def __init__(self,balance,acc_no):
        self.balance=balance
        self.acc_no=acc_no

    #debit method
    def debit(self,amt):
        self.balance-=amt
        print("Rs.",amt,"is debited")
        print("Total balance:",self.getbal())

    #credit method
    def credit(self,amt):
        self.balance+=amt
        print("Rs.",amt,"is credited")
        print("Total balance:",self.getbal())
    def getbal(self):
        return self.balance
acc1=Account(10000,12345)
acc1.debit(1000)
acc1.credit(500)