
# Restaurant Menu
print("===== RESTAURANT MENU =====")
print("1. Pizza - Rs. 150")
print("2. Burger - Rs. 100")
print("3. Sandwich - Rs. 80")
print("4. Pasta - Rs. 120")
print("5. Coffee - Rs. 50")

# Get customer's choice
choice = int(input("Enter your choice (1-5): "))

# Check selected item
if choice == 1:
    print("You selected Pizza")
    print("Price: Rs. 150")
elif choice == 2:
    print("You selected Burger")
    print("Price: Rs. 100")
elif choice == 3:
    print("You selected Sandwich")
    print("Price: Rs. 80")
elif choice == 4:
    print("You selected Pasta")
    print("Price: Rs. 120")
elif choice == 5:
    print("You selected Coffee")
    print("Price: Rs. 50")
else:
    print("Invalid choice!")
