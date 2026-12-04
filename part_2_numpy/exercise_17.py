import numpy as np

a = np.array([1.0, 2.0, 3.0])
b = np.array([4.0, 6.0, 8.0])

kc = np.linalg.norm(a-b)
print("Khoảng cách:", kc)

def distance(u, v):
    if u.shape != v.shape:
        raise ValueError("Hai vector phải có cùng kích thước.")
    return float(np.linalg.norm(u - v))

print(distance(a, b))

pairs = [
    ([0.0, 0.0], [3.0, 4.0]),
    ([1.5, -2.0, 4.0], [-1.5, 2.0, 4.0]),
    ([2.0, 5.0, 1.0, 0.0], [2.0, 5.0, 1.0, 0.0]),
]

for u, v in pairs:
    print(distance(np.array(u), np.array(v)))