
# Get number from user
num = int(input("Enter a number: "))

# Check 3-digit number and last digit is 7
if (num >= 100 and num <= 999) and (num % 10 == 7):
    print("Number is a 3-digit number and its last digit is 7")
else:
    print("Condition not satisfied")
