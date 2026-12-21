# 11. Magic Methods
# Create a Product class and implement str(), repr(), and eq(). Compare twoproducts and display them properly.

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"Name: {self.name} , Price: {self.price}"

    def __repr__(self):
        return f"Product({self.name},{self.price})"

    def __eq__(self, obj):
        return self.name == obj.name

p1 = Product('Laptop',50000)
p2 = Product('Mouse',500)
p3 = Product('Keyboard',5000)

print(p1)
print(p2)

print("-----")

print(repr(p3))

print("-----")

print(p1==p2)
print(p2==p3)