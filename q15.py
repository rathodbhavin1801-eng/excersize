
# Get student details
marks = float(input("Enter student's marks: "))
attendance = float(input("Enter student's attendance percentage: "))

# Check scholarship eligibility
if marks > 85 and attendance > 90:
    print("Student is eligible for scholarship")
else:
    print("Student is not eligible for scholarship")
