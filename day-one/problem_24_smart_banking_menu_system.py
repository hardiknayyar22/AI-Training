balance = 0
account_created = False

while True:
    print("\nSMART BANKING SYSTEM")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    match choice:
        case "1":
            if account_created:
                print("Account already exists.")
            else:
                try:
                    amount = float(input("Enter the opening amount (minimum Rs. 1000): "))

                    if amount < 1000:
                        print("Opening amount must be at least Rs. 1000.")
                    else:
                        balance = amount
                        account_created = True
                        print("Account created successfully.")
                        print("Your balance is Rs.", balance)
                except ValueError:
                    print("Please enter a valid amount.")

        case "2":
            if account_created == False:
                print("Please create an account first.")
            else:
                try:
                    amount = float(input("Enter amount to deposit: "))

                    if amount <= 0:
                        print("Deposit amount must be greater than zero.")
                    else:
                        balance = balance + amount
                        print("Money deposited successfully.")
                        print("Your new balance is Rs.", balance)
                except ValueError:
                    print("Please enter a valid amount.")

        case "3":
            if account_created == False:
                print("Please create an account first.")
            else:
                try:
                    amount = float(input("Enter amount to withdraw: "))

                    if amount <= 0:
                        print("Withdrawal amount must be greater than zero.")
                    elif amount > balance:
                        print("You do not have enough balance.")
                    else:
                        balance = balance - amount
                        print("Please collect your money.")
                        print("Your new balance is Rs.", balance)
                except ValueError:
                    print("Please enter a valid amount.")

        case "4":
            if account_created == False:
                print("Please create an account first.")
            else:
                print("Your current balance is Rs.", balance)

        case "5":
            print("Thank you for using the banking system.")
            break

        case _:
            print("Invalid choice. Please select a number from 1 to 5.")
