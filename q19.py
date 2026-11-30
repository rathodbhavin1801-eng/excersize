
# Water Bill Calculator

units = int(input("Enter water consumption units: "))

# Calculate water bill
if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = (100 * 5) + (units - 100) * 8
elif units <= 300:
    bill = (100 * 5) + (100 * 8) + (units - 200) * 10
else:
    bill = (100 * 5) + (100 * 8) + (100 * 10) + (units - 300) * 15

# Display bill
print("Water Consumption:", units, "units")
print("Total Water Bill: Rs.", bill)
    