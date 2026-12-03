age = int(input("Enter passenger age: "))

print("Select Travel Class:")
print("1. Sleeper - Rs. 200")
print("2. AC 3 Tier - Rs. 500")
print("3. AC 2 Tier - Rs. 800")
print("4. AC First Class - Rs. 1200")

choice = int(input("Enter your class choice: "))

if choice == 1:
    fare = 200
elif choice == 2:
    fare = 500
elif choice == 3:
    fare = 800
elif choice == 4:
    fare = 1200
else:
    fare = 0
    print("Invalid class choice")

if fare > 0:
    if age < 5:
        fare = 0
    elif age <= 12:
        fare = fare / 2
    elif age >= 60:
        fare = fare * 0.6

    print("Ticket Fare: Rs.", fare)