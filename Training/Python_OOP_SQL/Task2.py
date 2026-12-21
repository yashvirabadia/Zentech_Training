# Create an Employee class with name, salary, and department. Initialize them using init().

class Employee:

    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

e1 = Employee('John',25000,'Backend')
print(e1.name)
print(e1.salary)
print(e1.department)