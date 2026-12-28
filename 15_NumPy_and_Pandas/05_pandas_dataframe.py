# Create and inspect a Pandas DataFrame.
import pandas as pd

data = {"name": ["Asha", "Ravi", "Mina"], "marks": [82, 91, 76]}
frame = pd.DataFrame(data)
print(frame)
print("\nSummary:")
print(frame.describe())
