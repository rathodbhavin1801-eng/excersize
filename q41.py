positive = 0
negative = 0
zero = 0

for i in range(10):
    num = int(input("Enter a number: "))

    if num > 0:
        positive = positive + 1

    elif num < 0:
        negative = negative + 1

    else:
        zero = zero + 1

print("\n Positive numbers:", positive)
print("Negative numbers:", negative)
print("Zero numbers:", zero)