import numpy as np

rng = np.random.default_rng(42)
x1 = rng.normal(0, 1, size=100)
x2 = 2.0 * x1 + rng.normal(0, 0.3, size=100)
x3 = -1.8 * x1 + rng.normal(0, 0.4, size=100)
x4 = rng.normal(5, 10, size=100)

data = np.column_stack([x1, x2, x3, x4])
print(data)
corr = np.corrcoef(data, rowvar=False)

print(np.round(corr, 2))

#x1 - x2: tương quan dương cao
#x1 - x3: tương quan âm cao
#x1 - x4: gần như không tương quan
#tương quan gần 1: dương cao, gần -1: âm cao, gần 0: không tương quan