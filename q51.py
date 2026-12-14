#create a function named check_age() that accepts age and returns wheather the person is eligible to vote. 

def check_age(age):
    if age >= 18:
        print("You are eligible to vote.")
    else:
        print("You are not eligible to vote.")

    return age

age=int(input("enter your age: "))
result=check_age(age)
