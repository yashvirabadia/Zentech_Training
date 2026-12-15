from Bank.bank import Bank

bank = Bank()

while True:
    print("\nWelcome to the Banking System")
    print("1. Open Account")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        name = ''
        password = ''
        while True:
            name = input("Enter your name: ")
            if name.strip() == "":
                print("Name cannot be empty. Please enter a valid name.")
            else:
                break
        while True:
            password = input("Enter your password: ")
            
            if password.strip() == "":
                print("Password cannot be empty. Please enter a valid password.")
            elif " " in password:
                print("Password cannot contain spaces. Please enter a valid password.")
            elif len(password) < 4:
                print("Password must be at least 4 characters long. Please enter a valid password.")
            elif not all(char.isalnum() or char in '@_#%$&*' for char in password ):
                print("password should only contain @_#%$&* special characters")
            else:
                amount = input("Enter initial amount: ")
                bank.open_account(name,password,amount)
                break

    elif choice == '2':
        account_number = input("Enter your account number: ")
        password = input("Enter your password: ")
        account_number = bank.validate_acc_num(account_number)

        if account_number is not None and bank.login(account_number, password):
            while True:
                print("\n1. Deposit")
                print("2. Withdraw")
                print("3. Transfer")
                print("4. Display Account Details")
                print("5. Display Transactions")
                print("6. Close Account")
                print("7. Apply for Loan")
                print("8. View My Loans")
                print("9. Pay EMI")
                print("10. Logout")

                sub_choice = input("Enter your choice: ")

                if sub_choice == '1':
                    amount = input("Enter amount to deposit: ")
                    bank.deposit(amount)

                elif sub_choice == '2':
                    amount = input("Enter amount to withdraw: ")
                    bank.withdraw( amount)

                elif sub_choice == '3':
                    to_account_number_input = input("Enter the recipient's account number: ")
                    to_account_number = bank.validate_acc_num(to_account_number_input)
                    if to_account_number is not None:
                        amount = (input("Enter amount to transfer: "))
                        bank.transfer(to_account_number, amount)

                elif sub_choice == '4':
                    bank.display_account_details()

                elif sub_choice == '5':
                    bank.display_transactions()

                elif sub_choice == '6':
                    close = bank.close_account()
                    if close:
                        break

                elif sub_choice == '7':
                    try:
                        amount = input("Enter loan amount: ")
                        time = int(input("Enter duration in months: "))
                        bank.apply_loan(amount, time)
                    except Exception as e:
                        print(repr(e))

                elif sub_choice == '8':
                    bank.display_loans()

                elif sub_choice == '9':
                    bank.pay_emi()

                elif sub_choice == '10':
                    bank.logout()
                    break

                else:
                    print("Invalid choice. Please try again.")

    elif choice == '3':
        print("Thank you for using the Banking System. Goodbye!")
        break

    else:
        print("Invalid choise.")