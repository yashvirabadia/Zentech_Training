# 16. Repository Pattern + SQL
# Create User and UserRepository. Implement create(), get_by_id(), get_all(), update(), and delete().

import mysql.connector

class User:

    def __init__(self,name,age):
        self.name = name
        self.age = age

class UserRepository:

    def __init__(self):

        self.connection = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            password = 'Yashvi@2308',
            database = 'Users'
        )

        self.cursor = self.connection.cursor()

    def create(self,user):

        self.cursor.execute("INSERT INTO users (name,age) VALUES (%s,%s)", (user.name, user.age))
        self.connection.commit()

        user.user_id = self.cursor.lastrowid

        print("User created successfully!")
        return user.user_id


    def get_by_id(self,user_id):

        self.cursor.execute("SELECT * FROM users WHERE user_id = %s",(user_id,))
        data = self.cursor.fetchone()

        if data:
            print("----Get by id----")
            print("name: ",data[1])
            print("age: ",data[2])

    def get_all(self):

        self.cursor.execute("SELECT * FROM users")

        data = self.cursor.fetchall()

        for row in data:
            print("----Get all----")
            print("name: ",row[1])
            print("age: ",row[2])


    def update(self, user):

        query = "UPDATE users SET name = %s, age = %s WHERE user_id = %s"
        values = (user.name, user.age, user.user_id)

        self.cursor.execute(query,values)

        self.connection.commit()

        if self.cursor.rowcount > 0:
            print("user updated successfully!")

    def delete(self,user_id):

        self.cursor.execute("DELETE FROM users WHERE user_id = %s",(user_id,))

        self.connection.commit()

        if self.cursor.rowcount > 0:
            print("user deleted successfully!")
    
    def close(self):
        self.cursor.close()
        self.connection.close()

repo = UserRepository()

u1 = User('John',20)
u2 = User('Dane',22)
u3 = User('Doe',21)

id1 = repo.create(u1)

repo.create(u2)

repo.get_by_id(id1)

repo.get_all()

u1.name = 'Yashvi'
u1.age = 21

repo.update(u1)

repo.get_by_id(id1)

repo.delete(id1)

repo.get_all()
