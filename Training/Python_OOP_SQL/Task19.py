# 19. Factory Method
# Create PaymentFactory that returns the appropriate payment object for card, upi, or paypal.

class Card:
    def pay(self,amount):
        print(f"Paid {amount} by card")

class UPI:
    def pay(self,amount):
        print(f"Paid {amount} by UPI")

class PayPal:
    def pay(self,amount):
        print(f"Paid {amount} by PayPal")

class FactoryPayment:
    def method(self,type):
        methods = {
            "Card": Card,
            "UPI": UPI,
            "PayPal": PayPal
        }

        if type in methods:
            return methods[type]()

p1 = FactoryPayment()
payment = p1.method("UPI")
payment.pay(500)