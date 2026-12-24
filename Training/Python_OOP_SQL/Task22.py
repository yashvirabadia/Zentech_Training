# 22. Strategy Pattern + Polymorphism
# Create DiscountStrategy with NoDiscount, PercentageDiscount, and FixedDiscount. Let an order use any strategy
# without changing its own code.


import mysql.connector
from abc import ABC, abstractmethod

class Database:

    def connect(self):
        return mysql.connector.connect(
            host='localhost',
            user='root',
            password='Yashvi@2308',
            database='ecommers'
        )

class Order:

    def __init__(self,db):
        self.db = db

    def get_products(self,product_ids):
        connection = self.db.connect()
        cursor = connection.cursor(dictionary=True)

        ids = ",".join(["%s"] * len(product_ids))

        query = f"SELECT product_id, name, price FROM products WHERE product_id IN ({ids})"
        cursor.execute(query,tuple(product_ids))
        return cursor.fetchall()

    def save_order(self, customer_id, items, total):

        connection = self.db.connect()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("INSERT INTO orders (customer_id,total_amount, status) VALUES (%s, %s, %s)",(customer_id, total, "PENDING"))

        order_id = cursor.lastrowid

        for item in items:
            cursor.execute("INSERT INTO order_items (order_id,product_id, quantity, price) VALUES (%s, %s, %s, %s)", (order_id, item['product_id'],item['quantity'],item['price']))
        connection.commit()

        return order_id



    def update_order(self, order_id, status):

        connection = self.db.connect()
        cursor = connection.cursor()

        cursor.execute("UPDATE orders SET status = %s WHERE order_id = %s",(status, order_id))

        if cursor.rowcount != 1:
            print("Order not found")

        connection.commit()


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

class CardPayment(Payment):
    def pay(self, amount):

        if amount >= 0:
            print(f"Payment of Rs.{amount} done by Card")
            return True
        else:
            print("Enter valid amount")

class UPIPayment(Payment):
    def pay(self, amount):
    
        if amount >= 0:
            print(f"Payment of Rs.{amount} done by UPI")
            return True
        else:
            print("Enter valid amount")


class Email:

    def send(self, email, msg):
        print("------Email------")
        print("To: ",email)
        print("Msg: ",msg)
        print("-----------------")

class Discount(ABC):
    @abstractmethod
    def calc(self, amount):
        pass
#NoDiscount, PercentageDiscount, and FixedDiscount
class NoDiscount(Discount):
    def calc(self, amount):
        return amount

class TwentyPercentageDiscount(Discount):
    def calc(self, amount):
        return amount*0.2
    
class FixedDiscount(Discount):
    def calc(self, amount):
        return amount*0.1

class OrderService:
    def __init__(self, order, payment, email, discount):
        self.order = order
        self.payment = payment
        self.email = email
        self.discount = discount

    def place_order(self, customer_id, email, items):

        if not items:
            print("order is empty")
            return

        ids = [item['product_id'] for item in items]

        products = self.order.get_products(ids)

        map = {p['product_id']: p for p in products}

        total = 0.0
        order_items = []
        for item in items:

            product_id = item['product_id']
            quantity = item['quantity']

            if quantity <= 0:
                print("Invalid quantity")
                return
            if product_id not in map:
                print("Product not found")

            product = map[product_id]
            price = product['price']

            total += float(price*quantity)

            order_items.append({
                'product_id': product_id,
                'quantity': quantity,
                'price': price
            })

        discount = self.discount.calc(total)
        amount = total - discount

        order_id = self.order.save_order(customer_id, order_items, amount)

        if self.payment.pay(amount):
            self.order.update_order(order_id, "PAID")

            self.email.send(email,f"Order {order_id} has placed. amount: {amount}")

            print(f"Order {order_id} has placed")
            print(f"Total: {total}")
            print(f"Discount: {discount}")
            print(f"Amount paid: {amount}")

        else:
            self.order.update_order(order_id, "Payment Failed")
            print("Payment Failed!")


db = Database()
order = Order(db)

payment = UPIPayment()
email = Email()
discount = FixedDiscount()

order_service = OrderService(order, payment, email, discount)

customer_id = 1
customer_email = 'john@gmail.com'

items = [
    {'product_id': 1, 'quantity':2}, {'product_id': 2, 'quantity':3}
]

order_service.place_order(customer_id, customer_email, items)
