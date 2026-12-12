from abc import ABC , abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self,amount):
        pass

class UPI(Payment):
    def pay(self,amount):
        print("Paid using UPI :",amount)

class Card(Payment):
    def pay(self,amount):
        print("Paid using card :",amount)

p1=UPI()
p2=Card()

p1.pay(1000)
p2.pay(2000)