# Combine conditions with and, or, and not.
age = int(input("Enter age: "))
has_ticket = input("Do you have a ticket? (yes/no): ").strip().lower() == "yes"

if age >= 13 and has_ticket:
    print("Entry conditions met")
else:
    print("Entry conditions not met")
