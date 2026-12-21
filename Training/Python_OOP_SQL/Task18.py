# 18. OOP + SQL Relationships
# Create Customer, Order, OrderItem, and Product objects loaded from SQL so customer.orders, order.items, and
# item.product work.

class Product:
    def __init__(self, product_id,name, price):
        self.product_id = product_id
        self.name = name
        self.price = price

class OrderItem:
    def __init__(self,order_item_id, product, quantity):
        self.order_item_id = order_item_id
        self.product = product
        self.quantity = quantity

    def subtotal(self):
        return self.product.price * self.quantity


class Order:
    def __init__(self, order_id, order_date):
        self.order_id = order_id
        self.order_date = order_date
        self.items = []

    def add_item(self,item):
        self.items.append(item)

    def total(self):
        ttl = sum(item.subtotal() for item in self.items)
        return ttl


class Customer:
    def __init__(self, customer_id, name, email):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.orders = []

    def add_orders(self, order):
        self.orders.append(order)

import mysql.connector

def get_customer(customer_id):

    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Yashvi@2308',
        database='ecom'
    )

    cursor = connection.cursor()

    try:
        cursor.execute("SELECT * FROM customers WHERE customer_id = %s",(customer_id,))
        data = cursor.fetchone()

        if data is None:
            return None

        cust = Customer(data[0], data[1], data[2])

        cursor.execute("SELECT order_id, order_date from orders where customer_id = %s", (customer_id,))
        orders = cursor.fetchall()

        for row in orders:
            order = Order(row[0], row[1])

            cursor.execute("""
                            select oi.order_item_id, oi.quantity,
                            p.product_id, p.name, p.price
                            from order_items oi
                            join products p
                            on oi.product_id = p.product_id
                            where oi.order_id = %s""", (order.order_id,))

            items = cursor.fetchall()


            for item in items:
                product = Product(item[2],item[3], item[4])

                order_item = OrderItem(item[0], product, item[1])

                order.add_item(order_item)
            cust.add_orders(order)

        return cust

    except Exception as e:
        print(f"Error: {e}")

    finally:
        cursor.close()
        connection.close()



customer = get_customer(1)

if customer:
    print(f"Customer name: {customer.name}")
    print(f"Email: {customer.email}\n")

    for order in customer.orders:
        print(f"ID: {order.order_id}             Order date: {order.order_date}")
        for item in order.items:
            print(f"product: {item.product.name}, Qty: {item.quantity}, Total: {item.subtotal()}")

        print("------------")
        print(f"Grand Total: {order.total()}\n")
else:
    print("customer not found")