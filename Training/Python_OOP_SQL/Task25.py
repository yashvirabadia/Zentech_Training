# 25. Advanced SQL
# Using the e-commerce database, write queries for top 5 customers by spending, top 5 products by sales, monthly
# revenue, customers who never ordered, products never purchased, and average order value.

import mysql.connector

connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='Yashvi@2308',
            database='ecommers'
        )

cursor = connection.cursor()

# top 5 customers by spending
query = """SELECT c.name, SUM(total_amount) AS total_spending FROM customers as c
            JOIN orders as o
            ON c.customer_id = o.customer_id
            GROUP BY c.name
            ORDER BY total_spending DESC
            LIMIT 5"""
cursor.execute(query)
data = cursor.fetchall()

print("----Top 5 customers by their spending----")
for row in data:
    print(f"Name: {row[0]}     Total: {row[1]}")
print("-----------------------------------------")

# top 5 products by sales
query = """SELECT p.name, SUM(oi.quantity) AS total_sold FROM products p 
            JOIN order_items oi
            ON p.product_id = oi.product_id
            GROUP BY p.name
            ORDER BY total_sold DESC
            LIMIT 5"""
cursor.execute(query)
data = cursor.fetchall()

print("----top 5 products by sales----")
for row in data:
    print(f"Name: {row[0]}     Total: {row[1]}")
print("-------------------------------")

# monthly revenue

# cursor.execute("ALTER TABLE orders ADD COLUMN date DATETIME DEFAULT CURRENT_TIMESTAMP")
# connection.commit()

query = """SELECT YEAR(date) as year, MONTH(date) as month, SUM(total_amount) as monthly_revenue
            FROM orders
            WHERE status = 'PAID'
            GROUP BY year,month
            ORDER BY year,month"""
cursor.execute(query)
data = cursor.fetchall()

print("----Monthly revenue----")
for row in data:
    print(f"Year: {row[0]}     Month: {row[1]}  monthly revenue: {row[2]}")
print("------------------------")



query = """SELECT c.name, c.email
            FROM customers c
            LEFT JOIN orders o
            ON c.customer_id = o.customer_id
            WHERE o.order_id IS NULL"""
cursor.execute(query)
data = cursor.fetchall()

print("----customers who never ordered----")
if data:
    for row in data:
        print(f"Name: {row[0]}     EMAIL: {row[1]}")
    print("------------------------------------")


query = """SELECT p.name, p.price FROM products p
            LEFT JOIN order_items oi
            ON p.product_id = oi.product_id
            LEFT JOIN orders o
            ON oi.order_id = o.order_id
            and o.status = 'PAID'
            WHERE o.order_id IS NULL
            """
cursor.execute(query)
data = cursor.fetchall()

print("----products never purchased----")
if data:
    for row in data:
        print(f"Name: {row[0]}     Price: {row[1]}")
    print("--------------------------------")



query = """SELECT AVG(total_amount) as avg_aorder_value 
            FROM orders
            WHERE status = 'PAID'
            """
cursor.execute(query)
data = cursor.fetchall()

print("----average order value----")
for row in data:
    print(f"Avg order value: {row[0]}")
print("---------------------------")