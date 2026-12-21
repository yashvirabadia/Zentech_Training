# super()Create Employee → Developer → SeniorDeveloper and use super() to initialize parent attributes.

class Employee:


    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print("---------")
        print("Name: ",self.name)
        print("Salary: ",self.salary)
        print("Company: ",self.company_name)

class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

class SeniorDeveloper(Developer):
    def __init__(self, name, salary, language, team_size):
        super().__init__(name, salary, language)
        self.team_size = team_size

    def display(self):
        print("Name: ",self.name)
        print("Salary: ",self.salary)
        print("language: ",self.language)
        print("team size: ",self.team_size)

sd = SeniorDeveloper('John', 50000, 'Python', 20)
sd.display()