# Use a condition inside another condition.
username = input("Username: ")
password = input("Password: ")

if username == "student":
    if password == "python123":
        print("Access granted")
    else:
        print("Incorrect password")
else:
    print("Unknown user")
