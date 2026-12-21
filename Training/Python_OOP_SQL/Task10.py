# Basic SQL + OOP
# Create a products SQL table and write Python code to insert, fetch, update, and delete a product.
import mysql.connector

class Product:
    def __init__(self, name, price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

connection = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = 'Yashvi@2308',
    database = 'Product'
)

cursor = connection.cursor()

def insert(product):
    query = "INSERT INTO products (name,price,quantity) VALUES (%s,%s,%s)"
    value = (product.name, product.price, product.quantity)

    cursor.execute(query,value)
    connection.commit()

def fetch():
    query = "SELECT * FROM products"
    cursor.execute(query)
    products = cursor.fetchall()

    for product in products:
        print(product)

def update(id,new_price):
    cursor.execute("UPDATE products set price = %s where product_id = %s",(new_price,id))
    connection.commit()

def delete(id):
    cursor.execute("delete from Products where product_id = %s",(id,))
    connection.commit()

p = Product('Laptop',50000,2)

insert(p)
fetch()
update(1,70000)
fetch()
delete(1)
fetch()

cursor.close()
connection.close()