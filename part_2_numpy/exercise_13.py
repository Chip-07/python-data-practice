import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print(A-B)
print(A+B)
print(A*B)
print(A@B)
print(A.T)
print("Det A:", round(np.linalg.det(A), 2))