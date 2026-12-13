'''make one bank account simulator:allow users to deposit and
withdraw money repetadly until they select exit.'''

balance = float(input("Enter your initial balance: ₹"))

while True:
    print("\n===== BANK ACCOUNT =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        amount = float(input("Enter deposit amount: ₹ "))

        if amount > 0:
            balance += amount
            print("Deposit successful!")
            print("Updated Balance: ₹", balance)
        else:
            print("Enter a valid amount!")

    elif choice == 2:
        amount = float(input("Enter withdrawal amount: ₹"))

        if amount > 0 and amount <= balance:
            balance -= amount
            print("Withdrawal successful!")
            print("Updated Balance: ₹", balance)
        else:
            print("Insufficient balance or invalid amount!")

    elif choice == 3:
        print("Your Current Balance: ₹", balance)

    elif choice == 4:
        print("Thank you for using our bank!")
        print("Final Balance: ₹", balance)
        break

    else:
        print("Invalid choice!")
