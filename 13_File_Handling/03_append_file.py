# Append new text without replacing existing file content.
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("A new note\n")

print("Text appended to notes.txt")
