# Data ClassesConvert a normal Product class into a Python @dataclass with name, price, and quantity.

from dataclasses import dataclass

@dataclass
class Product:
    name: str
    category: str
    price: int 

p1 = Product('Laptop', 'Electronic', 80000)
print(p1.name)
print(p1.category)
print(p1.price)