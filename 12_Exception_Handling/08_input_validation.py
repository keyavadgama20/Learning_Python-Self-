# Validate numeric input with exception handling.
try:
    age = int(input("Enter your age: "))
    print("Entered age:", age)
except ValueError:
    print("Please enter a whole number.")
