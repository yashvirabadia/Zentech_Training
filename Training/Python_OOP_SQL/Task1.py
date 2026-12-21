# Create a Student class with name, age, and course. Create 3 objects and display their information.
class Student:

    def display_details(self):
        print("---------")
        print("Name: ",self.name)
        print("age: ",self.age)
        print("Course: ",self.course)

s1 = Student()
s1.name = 'Yashvi'
s1.age = 21
s1.course = 'B.Tech'

s2 = Student()
s2.name = 'Drashti'
s2.age = 21
s2.course = 'MCA'

s3 = Student()
s3.name = 'Bansi'
s3.age = 21
s3.course = 'BCA'

s1.display_details()
s2.display_details()
s3.display_details()
