# Select rows from a DataFrame using a condition.
import pandas as pd

data = {"name": ["Asha", "Ravi", "Mina"], "marks": [82, 91, 76]}
frame = pd.DataFrame(data)
print(frame[frame["marks"] >= 80])
