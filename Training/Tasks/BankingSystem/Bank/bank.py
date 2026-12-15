from .account import Account
from .login_logout import LoginLogout
from .transaction import Transaction
from .loan import Loan
from . import Data
from decimal import Decimal

class Bank:

    def __init__(self):
        self.login_logout = LoginLogout()

    def validate_acc_num(self, account_number):
        try:
            return int(account_number)
        except (ValueError, TypeError):
            print("Invalid account number. Please enter a valid integer.")
            return None

    def validate_amount(self,amount):
        try:
            return Decimal(amount)
        except Exception:
            print("Enter valid amount")
            return None

    def open_account(self, name, password, balance=0):
        balance = self.validate_amount(balance)
        if not balance:
            return None
        
        if balance < 0:
            print("Initial balance cannot be negative.")
            return None
        
        account = Account(name, password, balance)
        Data.accounts[account.account_number] = account
        Data.bank_balance += balance

        print(f"Account opened successfully! Account Number: {account.account_number}")
        return account.account_number

    def find_account(self, account_number):

        account_number = self.validate_acc_num(account_number)

        if account_number is None:
            return None
        if account_number in Data.accounts:
            return Data.accounts[account_number]
        print("Account not found.")
        return None

    def display_account_details(self):
        account = self.get_logged_in_account()
        if account:
            account.display_details()

    def login(self, account_number, password):
        account_number  = self.validate_acc_num(account_number)

        if account_number is not None:
            return self.login_logout.login(account_number, password)

    def logout(self):
        self.login_logout.logout()

    def get_logged_in_account(self):
        account = self.login_logout.logg_in_account
        if account is None:
            print("No account is currently logged in.")
            return None
        if account.status != "active":
            print("Logged-in account is not active.")
            return None
        return account

    def deposit(self, amount):

        account = self.get_logged_in_account()
        amount = self.validate_amount(amount)

        if account:
            if not amount:
                return
            if amount <= 0:
                print("Deposit amount must be positive.")
                return
            account.balance += amount
            Data.bank_balance += amount

            Transaction.record(account.account_number, "deposit", amount)

            print(f"Deposited {amount} to account {account.account_number}. New balance: {account.balance}")


    def withdraw(self, amount):

        account = self.get_logged_in_account()

        amount = self.validate_amount(amount)
        if account:
            if not amount:
                return
            if amount <= 0:
                print("Withdrawal amount must be positive.")
                return
            if account.balance >= amount:
                account.balance -= amount
                Data.bank_balance -= amount

                Transaction.record(account.account_number, "withdraw", amount)

                print(f"Withdrew {amount} from account {account.account_number} \nNew balance: {account.balance}")
            else:
                print("Insufficient funds.")
                return


    def transfer(self, to_account_number, amount):
        from_account = self.get_logged_in_account()
        amount = self.validate_amount(amount)

        if not amount:
            return

        to_account = self.find_account(to_account_number)

        if to_account is None or to_account.status != "active":
            print("Receiver account is not active or does not exist.")
            return
        if from_account.account_number == to_account_number:
            print("Cannot transfer to the same account.")
            return

        if from_account and to_account:
            if not self.validate_amount(amount):
                return
            if amount <= 0:
                print("Transfer amount must be positive.")
                return
            if from_account.balance >= amount:
                from_account.balance -= amount
                to_account.balance += amount

                Transaction.record(from_account.account_number, "transferred", amount)
                Transaction.record(to_account.account_number, "received", amount)

                print(f"Transferred {amount} from account {from_account.account_number} to account {to_account.account_number}.")
            else:
                print("Insufficient funds.")
                return

    def display_transactions(self):
        account = self.get_logged_in_account()
        # account = self.find_account(account_number)

        if account:
            transactions = Data.transactions.get(account.account_number, [])
            if not transactions:
                print("No transactions found for this account.")
                return
            print(f"Transactions for account {account.account_number}:")
            for transaction in transactions:
                print(transaction)


    def close_account(self):
        account = self.get_logged_in_account()
        # account = self.find_account(account_number)

        if account:
            if account.balance > 0:
                print("Account cannot be closed. Please withdraw all funds before closing the account.")
                return 0

            loans = Data.loans.get(account.account_number, [])
            for loan in loans:
                if loan.status == 'active':
                    print('Cannot close account.\nThere is an active loan, pay it first.')
                    return 0

            account.status = "closed"
            print(f"Account {account.account_number} has been closed.")
            self.login_logout.logout()
            return 1

    def display_bank_balance(self):
        print(f"Bank Balance: {Data.bank_balance}")
        return Data.bank_balance

    def apply_loan(self, amount, time):

        account = self.get_logged_in_account()

        if account is None:
            return
        
        loans = Data.loans.get(account.account_number, [])
        for loan in loans:
            if loan.status == 'active':
                print('There is an active loan, pay it first.')
                return

        amount = self.validate_amount(amount)
        if not amount:
            return
        if amount <= 5000:
            print("Loan amount must be non zero and positive")
            return
        if time <= 0:
            print("Loan duration must be non zero and positive")
            return
        if amount > Data.bank_balance:
            print("Bank doesn't have enough funds")
            return


        loan = Loan(account.account_number, amount, time)

        # print("ttl loans: ",len(Data.loans[account.account_number]))

        account.balance += amount
        Data.bank_balance -= amount

        Transaction.record(account.account_number, "loan credited", amount)

        print("Loan approved successfully!")


    def display_loans(self):

        account = self.get_logged_in_account()

        if account is None:
            return
        
        loans = Data.loans.get(account.account_number,[])

        if not loans:
            print("No loans found")
            return

        for loan in loans:
            print("id: ",loan.id)
            print("loan_amount: ",loan.amount)
            print("EMI: ",loan.emi)
            print("remaining amount: ",loan.remaining_amount)
            print("paid installments: ",loan.paid_installments)
            print("---------------------------")

    def pay_emi(self):
        account = self.get_logged_in_account()
        if account is None:
            return

        loans = Data.loans.get(account.account_number,[])

        loan = None
        
        for l in reversed(loans):
            if l.status == 'active':
                loan = l
                break
        if loan is None:
            print("Loan not found")
            return
        if loan.status != 'active':
            print("Loan is closed")
            return
        
        payment = min(loan.emi, loan.remaining_amount)

        if account.balance < payment:
            print("Insufficient balance to pay EMI.")
            return

        account.balance -= payment
        Data.bank_balance += payment

        loan.remaining_amount = round(
            loan.remaining_amount - payment, 2
        )

        loan.paid_installments += 1

        Transaction.record(
            account.account_number,
            "loan EMI payment",
            payment
        )

        if loan.remaining_amount <= 0.01:
            loan.remaining_amount = 0
            loan.status = "closed"
            print("Congratulations! Your loan is fully paid.")
        else:
            print("EMI paid successfully!")

        print(f"Amount Paid: {payment}")
        print(f"Remaining Amount: {loan.remaining_amount}")
        print(f"Remaining Installments: {loan.time - loan.paid_installments}")