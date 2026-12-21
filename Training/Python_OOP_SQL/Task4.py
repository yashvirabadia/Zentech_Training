# Add display_info() as an instance method, change_company() as a class method, 
# and is_valid_salary() as a staticmethod to Employee.

class Employee:

    company_name = 'Zentech'

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print("---------")
        print("Name: ",self.name)
        print("Salary: ",self.salary)
        print("Company: ",self.company_name)
        

    @classmethod
    def change_company(cls,compnay):
        cls.company_name = compnay

    @staticmethod
    def is_valid_salary(salary):
        if salary <= 0:
            print("Invalid salary.")
            return

e1 = Employee('John',10000)
e1.display_info()

Employee.change_company('xyz')
e1.display_info()

Employee.is_valid_salary(-10000)
        
