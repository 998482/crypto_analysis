#Createaclasswith,,and.Addto,,and.Q1BankAccountattributesaccount_numberowner_namebalancemethodsdepositwithdrawcheckbalance
class BankAccount:
    def __init__(self,account_number,owner_name,balance):
        self.account_number=account_number
        self.owner_name=owner_name
        self.balance=balance
    def deposit(self,money):
        self.balance+=money
      
    def withdraw(self,money):
        self.balance-=money
      
    def check_balance(self):
        return self.balance
acc1=BankAccount(2303611530067,"Vikas",50000)
acc1.deposit(10000)
print(acc1.check_balance())
    
    