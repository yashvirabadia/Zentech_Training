# Encapsulation & PropertiesCreate a BankAccount class where balance cannot be directly changed 
# to a negative value. Use @property tovalidate it.

class BankAccount:

    account_num = 10001

    def __init__(self, name, balance):
        self.account_num = BankAccount.account_num
        BankAccount.account_num += 1

        self.name = name
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            print("Balance can't be negative")
            return
        self._balance = value

    def display(self):
        print("account num: ",BankAccount.account_num)
        print("name: ",self.name)
        print("balance: ",self.balance)

acc1 = BankAccount('Yashvi', 10000)
acc1.display()