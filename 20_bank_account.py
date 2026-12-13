class BankAccount:
    def __init__(self,account_holder,account_number,balance):
        self.account_holder=account_holder
        self.account_number=account_number
        self.__balance=balance

    def deposit(self,amount):
        if amount>0:
            print("\nDepositing:",amount)
            self.__balance+=amount
            print("\nDeposit Successful!")
        else:
            print("Error!")

    def withdraw(self,amount):
        if amount>0 :
            
            if self.__balance>=amount:
               print("\nWithdrawing:",amount)
               self.__balance-=amount
               print("Withdrawal Successful!")
            else:
              print("Insufficient Amount!")
        else:
            print("Invalid Amount!")

    def show_balance(self):
        print("\nCurrentt Balance:",self.__balance)

    def display(self):
        print("\nAccount Details:")
        print("Account Holder:",self.account_holder)
        print("Account Number:",self.account_number)
        print("Balance:",self.__balance)

    def transfer(self,tsr,amount):
        if self is not tsr:
          if amount>0 and self.__balance>=amount :
            self.__balance-=amount
            tsr.__balance+=amount
            print("Transfer Successful!")

          else:
            print("Transfer Failed!")
        else:
           print("Unable to transfer to self account!")






b1=BankAccount("Saketh",12345,100000)
b2=BankAccount("Rahul",12346,25000)

b1.display()
b1.deposit(50000)
b1.show_balance()
b1.withdraw(30000)
b1.show_balance()

b1.transfer(b2,50000)
b1.show_balance()
b2.show_balance()

b1.transfer(b1,10000)