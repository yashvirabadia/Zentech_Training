# Add a class variable company_name to Employee. Create multiple employees and demonstrate the differencebetween instance and class variables.

class Employee:

    company_name = 'Zentech'

    def __init__(self, name):
        self.name = name

    def display(self):
        print("---------")
        print("Name: ",self.name)
        print("Company: ",self.company_name)

e1 = Employee('Yashvi')
e2 = Employee('Krishna')

e1.display()
e2.display()

e1.company_name = 'xyz'

e1.display()
e2.display()

Employee.company_name = 'abc'

e2.display()
e1.display()