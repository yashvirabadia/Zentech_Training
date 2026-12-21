# 3. Inheritance + Polymorphism
# Create Payment with CreditCardPayment, UPIPayment, and PayPalPayment. Each implements pay() differently. Call
# pay() without checking the concrete type.
from abc import ABC,abstractmethod

class Payment(ABC):

    def __init__(self, amount):
        self.amount = amount

    @abstractmethod
    def pay(self):
        pass

class CreditCardPayment(Payment):

    def __init__(self, amount):
        super().__init__(amount)

    def pay(self):
        print(f"Paid {self.amount} by credit card")

class UPIPayment(Payment):

    def __init__(self, amount):
        super().__init__(amount)

    def pay(self):
        print(f"Paid {self.amount} from UPI")

class PayPalPayment(Payment):

    def __init__(self, amount):
        super().__init__(amount)

    def pay(self):
        print(f"Paid {self.amount} from PayPal")

p1 = CreditCardPayment(5000)
p2 = UPIPayment(2000)
p3 = PayPalPayment(3000)

p1.pay()
p2.pay()
p3.pay()