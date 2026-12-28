age = int(input("Enter a non-negative age: "))
if age < 0:
    raise ValueError("Age cannot be negative.")
print("Age:", age)
