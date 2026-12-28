class NegativeNumberError(Exception):
    pass

number = int(input("Enter a non-negative number: "))
if number < 0:
    raise NegativeNumberError("Negative number supplied.")
print(number)
