# Perform one arithmetic operation selected by the user.
a = float(input("First number: "))
operator = input("Choose +, -, *, or /: ").strip()
b = float(input("Second number: "))

if operator == "+":
    result = a + b
elif operator == "-":
    result = a - b
elif operator == "*":
    result = a * b
elif operator == "/":
    if b == 0:
        result = None
        print("Cannot divide by zero")
    else:
        result = a / b
else:
    result = None
    print("Unsupported operator")

if result is not None:
    print("Result:", result)
