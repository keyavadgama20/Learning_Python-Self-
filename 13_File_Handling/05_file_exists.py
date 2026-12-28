# Check whether a file exists before reading it.
from pathlib import Path

file_path = Path("notes.txt")
if file_path.exists():
    print("File found.")
else:
    print("File does not exist yet.")
