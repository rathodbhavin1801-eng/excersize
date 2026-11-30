
# ATM PIN and Withdrawal Program

correct_pin = 1234
balance = 10000

pin = int(input("Enter your ATM PIN: "))

# Check ATM PIN
if pin == correct_pin:
    print("PIN is correct.")

    amount = int(input("Enter withdrawal amount: "))

    # Check withdrawal amount
    if amount > 0:
        if amount <= balance:
            balance = balance - amount
            print("Withdrawal successful!")
            print("Remaining balance: Rs.", balance)
        else:
            print("Insufficient balance!")
    else:
        print("Invalid withdrawal amount!")

else:
    print("Incorrect ATM PIN!")
