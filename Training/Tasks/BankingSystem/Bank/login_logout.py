from . import Data

class LoginLogout:

    def __init__(self):
        self.logg_in_account = None

    def login(self, account_number, password):
        account = Data.accounts.get(account_number)

        if account is None:
            print("Account does not exist.")
            return False
        elif account.status != "active":
            print("Account is not active.")
            return False
        elif account.password == password:
            self.logg_in_account = account
            print(f"Login successful! Welcome, {account.name}.")
            return True
        else:
            print("Invalid password.")
            return False

    def logout(self):
        if self.logg_in_account:
            print("Logout successful!")
            self.logg_in_account = None
        else:
            print("No account is currently logged in.")

# from bank import Bank

# bank = Bank()

# acc = bank.open_account("John Doe", "password123", 1000)
# login_logout = LoginLogout()
# login_logout.login(10001, "password123")
# login_logout.logout()
# login_logout.login(10001, "wrongpassword")
# login_logout.logout()