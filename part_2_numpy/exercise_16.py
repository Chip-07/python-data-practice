import numpy as np

a = np.random.random_integers(1, 101, size=(3, 4))
b = np.random.random_integers(1, 101, size=4)
print(a)
print(b)
print(a+b)
c = np.random.random_integers(1, 101, size=3)
print(c)
print(a+c[:, np.newaxis])
