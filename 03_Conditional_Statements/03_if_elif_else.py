# Select one of several outcomes.
score = float(input("Enter a score from 0 to 100: "))

if score < 0 or score > 100:
    print("Invalid score")
elif score >= 90:
    print("Grade A")
elif score >= 75:
    print("Grade B")
elif score >= 60:
    print("Grade C")
else:
    print("Needs improvement")
