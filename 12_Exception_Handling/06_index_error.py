# Handle an invalid list index.
values = [10, 20, 30]

try:
    print(values[5])
except IndexError:
    print("That list position does not exist.")
