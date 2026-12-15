
class Account:

    account_number = 10001

    def __init__(self, name, password, balance=0):
        self.account_number = Account.account_number
        self.name = name
        self.password = password
        self.balance = balance
        self.status = "active"
        Account.account_number += 1


    def getdetails(self):
        return {
            "account_number": self.account_number,
            "name": self.name,
            "password": self.password,
            "balance": self.balance,
            "status": self.status
        }

    def display_details(self):
        print(f"Account Number: {self.account_number}")
        print(f"Name: {self.name}")
        print(f"Balance: {self.balance}")
        print(f"Status: {self.status}")
