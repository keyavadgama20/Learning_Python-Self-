try:
    a = float(input("Numerator: "))
    b = float(input("Denominator: "))
    print(a / b)
except ValueError:
    print("Enter numeric values.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
