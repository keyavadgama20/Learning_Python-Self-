# Combine multiple conditions into a simple eligibility check.
age = int(input("Enter age: "))
student = input("Are you a student? (yes/no): ").strip().lower()

if age < 0:
    print("Invalid age")
elif age < 18 or student == "yes":
    print("Discount available")
else:
    print("Standard ticket")
