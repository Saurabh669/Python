class bank:
    def __init__(self,bal,acc):
        self.bal=bal
        self.acc=acc

    def debit (self,amount):
        self.bal -= amount
        print("Rs.", amount, "Was debited" )
        print("Available balance:", self.get_bal())

    def credit (self, amount):
        self.bal += amount
        print("Rs.", amount,"was credited")
        print("Available balance:", self.get_bal())

    def get_bal(self):
        return self.bal

a1=bank(10000,12345)
a1.debit(1000)
a1.credit(1246)
a1.get_bal()

print()