password = "12345"
while True:
    user_password = input("Enter your password: ")

    if user_password == password:
        print("Password Verified Successfully!")
        break
    else:
        print("Incorrect Password! Try Again.")
