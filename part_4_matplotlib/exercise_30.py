import numpy as np
import matplotlib.pyplot as plt


a = np.random.default_rng(seed=42).normal(7, 1.2, 1000)

plt.figure(figsize=(8, 4.5))
plt.hist(a, bins=20)
plt.axvline(np.mean(a), color = "red", label='Trung bình', linestyle="--")
plt.axvline(np.median(a), color = "yellow", label='Trung vị', linestyle="--")

plt.title("Phân bố 1000 điểm số")
plt.xlabel("Điểm")
plt.ylabel("Số lượng")
plt.legend()
plt.show()