# Create and inspect a Pandas Series.
import pandas as pd

marks = pd.Series([82, 91, 76], index=["Asha", "Ravi", "Mina"])
print(marks)
print("Average:", marks.mean())
