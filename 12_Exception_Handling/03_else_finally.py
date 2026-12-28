try:
    number = int(input("Enter an integer: "))
except ValueError:
    print("Invalid input.")
else:
    print("You entered:", number)
finally:
    print("Program finished.")
