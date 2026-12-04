print("===== WELCOME TO ATM =====")

balance = 10000
correct_pin = '7400'

pin = input("Enter Your ATM PIN: ")

if pin == correct_pin:
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Exit")

        choice = input("\nEnter your Choice (1-4): ")

        if choice == "1":
            print("Your Account Balance is:", balance)

        elif choice == "2":
            amount = float(input("Enter amount to withdraw: "))

            if amount <= 0:
                print("Please enter a valid amount!")

            elif amount > balance:
                print("Insufficient Balance!")

            else:
                balance -= amount
                print("Withdrawl Successfull!")
                print("Remaining Balance:", balance)

        elif choice == "3":
            amount = float(input("Enter amount to deposit: "))

            if amount <= 0:
                print("Please enter a valid amount!")

            else:
                balance += amount
                print("Deposit Successfull!")
                print("Updated Balance:", balance)

        elif choice == "4":
            print("Thank You for using our ATM.")
            break

        else:
            print("Invalid Choice! Please Select between 1-4.")

else:
        print("Incorrect PIN! Access Denied.")