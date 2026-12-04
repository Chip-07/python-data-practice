import numpy as np

tong = 10000
rng = np.random.default_rng(seed=42)
a = rng.integers(1, 7, size = tong)

val, cnt = np.unique_counts(a)
xs = cnt/tong
print(xs)

#Xác suất xấp xỉ 1/6, tăng lên 100000 số càng chính xác