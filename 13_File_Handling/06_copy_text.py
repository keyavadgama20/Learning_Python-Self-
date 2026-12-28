# Copy text from one file to another.
from pathlib import Path

source = Path("notes.txt")
destination = Path("notes_copy.txt")

if source.exists():
    destination.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    print("Text copied.")
else:
    print("Create notes.txt first by running 01_write_file.py.")
