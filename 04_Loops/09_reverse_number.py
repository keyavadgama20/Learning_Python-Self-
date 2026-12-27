# Reverse the digits of a positive integer using a while loop.
number = int(input("Enter a positive integer: "))
temp = number
reversed_number = 0

while temp > 0:
    digit = temp % 10
    reversed_number = reversed_number * 10 + digit
    temp //= 10

print("Reversed number:", reversed_number)
