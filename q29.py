salary=int(input("Enter your salary: "))

if salary<15000:
    bonus=salary*0.05
elif salary<=30000:
    bonus=salary*0.10
elif salary<=50000:
    bonus=salary*0.15
else:
    bonus=salary*0.20

total_salary=salary+bonus

print("\nBasic salary: ",salary)
print("Bonus: ",bonus)
print("Total salary: ",total_salary)