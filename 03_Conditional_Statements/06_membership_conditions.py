# Use membership tests in conditional statements.
letter = input("Enter one letter: ").lower()

if letter in "aeiou" and len(letter) == 1:
    print("Vowel")
elif letter.isalpha() and len(letter) == 1:
    print("Consonant")
else:
    print("Please enter a single alphabetic character")
