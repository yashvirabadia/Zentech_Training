# InheritanceCreate Person as a parent class with Student and Teacher child classes. 
# Give Person common attributes and let eachchild have its own method.

class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self,name,age,course):
        super().__init__(name,age)
        self.course = course

    def display(self):
        print("name: ", self.name)
        print("course: ", self.course)

class Teacher(Person):
    def __init__(self,name,age,subject):
        super().__init__(name,age)
        self.subject = subject
    
    def display(self):
        print("name: ", self.name)
        print("subject: ", self.subject)

s1 = Student("john",21,'B.tech')
t1 = Teacher("dane",40,'Maths')

s1.display()
t1.display()
    