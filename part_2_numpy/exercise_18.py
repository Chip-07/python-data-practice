import numpy as np

a = np.array([10, 9, 5])
b = np.array([1, 2, 3])

print(a@b)
print(np.dot(a, b))

c = np.random.default_rng(seed=42).uniform(1, 100, size=5)
d = np.random.default_rng(seed=42).uniform(1, 100, size=5)
print(c@d)
print(np.dot(c,d))

e = np.random.default_rng(seed=42).uniform(1, 100, size=10)
f = np.random.default_rng(seed=42).uniform(1, 100, size=10)
print(e@f)
print(np.dot(e,f))