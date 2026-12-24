# 24. Transaction Management + SQL
# Implement create order → create order items → process payment → update order status. If any database operation
# fails, roll back the entire transaction.

import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='Yashvi@2308',
        database='ecommers'
    )

class OrderRepo:

    def __init__(self, connection):
        self.connection = connection

    def create_order(self, customer_id):

        cursor = self.connection.cursor()
        query = "INSERT INTO orders (customer_id, total_amount, status, fail_reason) VALUES (%s, %s, %s, %s)"

        cursor.execute(query, (customer_id, 0, 'PENDING', None))

        order_id = cursor.lastrowid

        self.connection.commit()

        return order_id

    def get_customer_id(self, name):
        cursor = self.connection.cursor()
        cursor.execute("SELECT customer_id FROM customers WHERE name = %s", (name,))

        result = cursor.fetchone()

        if result:
            return result[0]

        print("Customer not found. Register customer first")

        email = input("Enter customer email.")

        cursor.execute("INSERT INTO customers (name, email) VALUES (%s, %s)",(name, email))

        customer_id = cursor.lastrowid
        self.connection.commit()

        print("Customer registered")

        return customer_id



class PaymentService:

    def __init__(self, failure = False):
        self. failure = failure

    def process_pay(self, amount):
        if self.failure:
            return False
        return True

class NotificationService:
    def send(self, msg):
        print("------Notification------")
        print("Msg: ",msg)
        print("-----------------")


class OrderService:

    def __init__(self, repo, pay_service, notify_service):
        self.repository = repo
        self. pay_service = pay_service
        self. notify_service = notify_service

    def place_order(self, customer_id, items):

        order_id = self.repository.create_order(customer_id)

        connection = self.repository.connection
        cursor = connection.cursor()

        total_amount = 0.00

        try:
            connection.start_transaction()

            for name, quantity in items.items():
                if quantity <= 0:
                    raise Exception("quantity must be greater than 0")


                cursor.execute("SELECT product_id, price, stock FROM products WHERE name = %s", (name,))

                product = cursor.fetchall()

                if len(product) == 0:
                    raise Exception(f"Product {name} doesn't exist")

                product_id, price, stock = product[0]

                if(stock < quantity):
                    raise Exception(f"Not enough stock. We can give {stock} {name}")

                # frogot to insert into order_items table
                cursor.execute("INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (%s,%s,%s,%s)",(order_id,product_id,quantity,price))

                cursor.execute("UPDATE products SET stock = stock - %s WHERE product_id = %s", (quantity,product_id))

                total_amount += float(price*quantity)

            pay_success = self.pay_service.process_pay(total_amount)

            if not pay_success:
                raise Exception("Payment unsuccessful")

            cursor.execute("UPDATE orders SET total_amount = %s, status = %s, fail_reason = NULL WHERE order_id = %s",(total_amount, "PAID",order_id))
            connection.commit()

            print("\nOrder placed successfully!")
            print(f"Order ID: {order_id}")
            print(f"Total amount: {total_amount}")

            self.notify_service.send(f"Order id {order_id} has placed. \namount paid: {total_amount}")


        except Exception as e:

            connection.rollback()

            query = "UPDATE orders SET status = %s, fail_reason = %s Where order_id = %s"
            cursor.execute(query,('FAILED', str(e), order_id))

            connection.commit()

            print("Order Failed!")
            print(f"Reason: {e}")

            self.notify_service.send(f"Order id {order_id} has FAILED! \nReason: {e}")

        finally:
            cursor.close()

   

connection = get_connection()
repository = OrderRepo(connection)
payment_service = PaymentService()
notification_service = NotificationService()

order_service = OrderService(repository, payment_service, notification_service)

customer_name = input("Enter customer name: ")
customer_id = repository.get_customer_id(customer_name)

items = {}

print("\nEnter product name and its quantity. \nType 'done' in product name to order")

while True:
    product_name = input("Enter product: ")
    if product_name: 
        product_name.strip() 
    else:
        print("Product name is null")
        break
    if product_name.lower() == "done":
        break

    while True:
        try:
            quantity = int(input("Quantity: "))
            items[product_name] = quantity
            break
        except Exception:
            print("Enter valid quantity.")

if not items:
    print("No products selected")
else:
    order_service.place_order(customer_id, items)

connection.close()