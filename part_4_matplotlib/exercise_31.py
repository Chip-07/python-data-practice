import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(seed=42)
gio = rng.uniform(0, 8, size=100)
diem = np.clip(1.25*gio + rng.uniform(0, 0.8, size=100), 0, 10)

fig, bang = plt.subplots(1, 2, figsize = (11, 4.5))
bang[0].scatter(gio, diem,)

bang[0].set_title("Mối tương quan giữa số giờ học và điểm số")
bang[0].set_xlabel("Số giờ học (h)")
bang[0].set_ylabel("Điểm số")
bang[0].grid(alpha = 0.2)

diem = np.clip(-0.75*gio + 9.5 + rng.uniform(0, 0.8, size=100), 0, 10)
bang[1].scatter(gio, diem,)
bang[1].set_title("Mối tương quan giữa số giờ chơi game và điểm số")
bang[1].set_xlabel("Số giờ chơi game (h)")
bang[1].set_ylabel("Điểm số")
bang[1].grid(alpha = 0.2)

plt.tight_layout()
plt.show()