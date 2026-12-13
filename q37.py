
menu = {
    1: ("Pizza", 150),
    2: ("Burger", 100),
    3: ("Sandwich", 80),
    4: ("Dabeli", 50),
    5: ("Pasta", 120),
    6: ("Cold Drink", 40)
}

total = 0

while True:
    print("\n========== FOOD MENU ==========")
    print("1. Pizza       - Rs.150")
    print("2. Burger      - Rs.100")
    print("3. Sandwich    - Rs.80")
    print("4. Dabeli      - Rs.50")
    print("5. Pasta       - Rs.120")
    print("6. Cold Drink  - Rs.40")
    print("7. Exit")

    while True:
        choice = int(input("\nEnter your choice: "))

        if choice == 7:
            break

        if choice in menu:
            food, price = menu[choice]

            print("You selected:", food)

            quantity = int(input("Enter quantity: "))

            total = total + (price * quantity)

            print("Item added successfully!")

        else:
            print("Invalid choice!")

    break

print("\n========== FINAL BILL ==========")
print("Total Amount: Rs.", total)
print("Thank you for visiting!")
