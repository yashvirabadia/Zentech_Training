# 17. SQL Relationships
# Create customers, orders, order_items, and products. Write SQL to find a customer’s orders, products in an order,
# order total, and most expensive order.

import mysql.connector

connection = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = 'Yashvi@2308'
)

cursor = connection.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS Ecom")
cursor.execute("USE Ecom")

cursor.execute("CREATE TABLE IF NOT EXISTS products(product_id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL, price DECIMAL(10,2) NOT NULL)")
cursor.execute("CREATE TABLE IF NOT EXISTS customers(customer_id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL, email VARCHAR(100) UNIQUE NOT NULL)")
cursor.execute("""CREATE TABLE IF NOT EXISTS orders(
                order_id INT AUTO_INCREMENT PRIMARY KEY,
                customer_id INT NOT NULL,
                order_date DATE DEFAULT(CURRENT_dATE),
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id))""")
cursor.execute("""CREATE TABLE IF NOT EXISTS order_items(
                order_item_id INT AUTO_INCREMENT PRIMARY KEY,
                order_id INT NOT NULL,
                product_id INT NOT NULL,
                quantity INT NOT NULL,
                FOREIGN KEY (order_id) REFERENCES orders(order_id),
                FOREIGN KEY (product_id) REFERENCES products(product_id))""")

connection.commit()
print("Tables created")

# cursor.executemany("""
#                     INSERT INTO customers (name,email) VALUES (%s, %s)""",
#                     [
#                         ("Rahul","Rahul@gmail.com"),
#                         ("Priya","Priya@gmail.com"),
#                         ("Yashvi","Yashvi@gmail.com"),
#                         ("Krishna","Krishna@gmail.com")
#                     ])

# connection.commit()

# cursor.executemany("""
#                     Insert into products (name,price) values (%s,%s)""",
#                     [
#                         ('Laptop',80000),
#                         ('Mouse',500),
#                         ('Keyboard',5000),
#                         ('Speakers',8000)
#                     ])
# connection.commit()

# cursor.executemany("Insert into orders (customer_id) values (%s)",
#                    [
#                        (1,),
#                        (1,),
#                        (2,),
#                        (3,),
#                        (3,)
#                     ])
# connection.commit()

# cursor.executemany("insert into order_items (order_id,product_id,quantity) values (%s,%s,%s)",
#                    [
#                        (1,1,1),
#                        (1,2,2),
#                        (2,3,1),
#                        (2,4,1),
#                        (3,1,1),
#                        (3,3,2),
#                        (4,2,2)
#                    ])
# connection.commit()

# print("Data inserted")

def customer_orders(id):
    print("----customer orders----")

    query = "select c.name, o.order_id, o.order_date from customers c join orders o on c.customer_id = o.customer_id where c.customer_id = %s"
    cursor.execute(query,(id,))

    data = cursor.fetchall()
    for row in data:
        print(row)

def products_in_order(id):
    print("----products in an order----")

    query = "SELECT o.order_id,p.product_id,p.name,oi.quantity,p.price FROM order_items oi JOIN products p ON oi.product_id = p.product_id JOIN orders o ON oi.order_id = o.order_id WHERE o.order_id = %s"
    cursor.execute(query,(id,))
    for row in cursor.fetchall():
        print(row)

def order_total(id):
    print("----order total----")

    query = "select o.order_id, SUM(p.price * oi.quantity) AS total FROM orders o JOIN order_items oi ON o.order_id = oi.order_id JOIN products p ON oi.product_id = p.product_id WHERE o.order_id = %s Group by o.order_id"
    cursor.execute(query,(id,))

    data = cursor.fetchone()
    if data:
        print(f"Order id: {data[0]}")
        print(f"Total amount: {data[1]}")

def expensive_order():
    print("----expensive order----")

    query = """
            select o.order_id, c.name, sum(p.price*oi.quantity) as total
            from orders o
            join customers c
            on o.customer_id = c.customer_id
            join order_items oi
            on o.order_id = oi.order_id
            join products p
            on oi.product_id = p.product_id
            group by o.order_id, c.name
            order by total desc
            limit 1
            """
    cursor.execute(query)
    data = cursor.fetchone()
    if data:
        print(f"Order id: {data[0]}")
        print(f"Customer: {data[1]}")
        print(f"total: {data[2]}")

customer_orders(1)
order_total(1)
products_in_order(1)
expensive_order()

cursor.close()
connection.close()


