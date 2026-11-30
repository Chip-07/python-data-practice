import numpy as np
nA = np.arange(1, 26).reshape(5, 5)
print(nA[1, 2])
print(nA[2, :])
print(nA[:, 1])
print(nA[:3, :3])
print(nA[nA%2==0])