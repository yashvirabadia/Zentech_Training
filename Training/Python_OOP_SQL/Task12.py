# 12. Operator Overloading
# Create a Money class and implement +, -, ==, >, and < so two money objects can be compared and calculated.

class Money:
    def __init__(self,amount):
        self.amount = amount

    def __sub__(self, other):
        return Money(self.amount - other.amount)

    def __add__(self, other):
        return Money(self.amount + other.amount)

    def __eq__(self, other):
        return self.amount == other.amount

    def __gt__(self, other):
        return self.amount > other.amount

    def __lt__(self, other):
        return self.amount < other.amount

    def __str__(self):
        return f"{self.amount}"
    
m1 = Money(10000)
m2 = Money(5000)

print("m1 + m2 = ",m1+m2)
print("m1 - m2 = ",m1-m2)
print("m1 = m2 ",m1==m2)
print("m1 < m2 ",m1<m2)
print("m1 > m2 ",m1>m2)