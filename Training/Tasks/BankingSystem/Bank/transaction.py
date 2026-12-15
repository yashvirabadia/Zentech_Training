from datetime import datetime
from . import Data

class Transaction:

    transaction_id = 1

    def __init__(self, account_number, transaction_type, amount):
        self.transaction_id = Transaction.transaction_id
        Transaction.transaction_id += 1

        self.account_number = account_number
        self.transaction_type = transaction_type
        self.amount = amount
        self.date = datetime.now()

    def get_transaction_details(self):
        return {
            "transaction_id": self.transaction_id,
            "account_number": self.account_number,
            "transaction_type": self.transaction_type,
            "amount": self.amount,
            "date": self.date.strftime("%Y-%m-%d %H:%M:%S")
        }

    @classmethod
    def record(cls, account_number, transaction_type, amount):

        transaction = cls(account_number, transaction_type, amount)

        if account_number not in Data.transactions:
            Data.transactions[account_number] = []
        Data.transactions[account_number].append(transaction.get_transaction_details())