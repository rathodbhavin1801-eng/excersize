correct_password="12345"
attempts=0

while attempts<3:
    password = input("Enter your password: ")

    if password == correct_password:
        print("Correct Password! Login Successful.")
        break
    else:
        attempts = attempts + 1
        print("Wrong Password! Try Again.")

if attempts == 3:
    print("You have used all 3 chances. Access Denied.")