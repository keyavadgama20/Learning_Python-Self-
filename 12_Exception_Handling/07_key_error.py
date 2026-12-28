# Handle a missing dictionary key.
student = {"name": "Asha", "course": "Python"}

try:
    print(student["grade"])
except KeyError:
    print("The requested key is not available.")
