# Reshape a one-dimensional array into rows and columns.
import numpy as np

values = np.arange(1, 7)
matrix = values.reshape(2, 3)
print(matrix)
