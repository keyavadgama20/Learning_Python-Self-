def calculate(a, operator, b):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/" and b != 0:
        return a / b
    return None

print(calculate(12, "+", 3))
