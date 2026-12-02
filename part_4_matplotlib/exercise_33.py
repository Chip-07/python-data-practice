import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=42)
fig, bang = plt.subplots(2, 2, figsize=(10, 8.5))

#Câu 28
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
temperature = [28, 30, 29, 31, 32, 30, 27]
bang[0,0].plot(days, temperature, marker='o', label = "Nhiệt độ (˚C)")
bang[0,0].set_title("1. Biểu đồ nhiệt độ trong 7 ngày")
bang[0,0].set_xlabel("Ngày trong tuần")
bang[0,0].set_ylabel("Nhiệt độ (˚C)")
bang[0,0].grid(True, linestyle='--', alpha = 0.5)
bang[0,0].legend()

#Câu 29
subjects = ["Math", "Physics", "Programming", "English"]
scores = [8, 7, 9, 6]
bars = bang[0,1].bar(subjects, scores)
for bar in bars:
    height = bar.get_height()
    bang[0,1].text(
        bar.get_x() + bar.get_width()/2,
        height + 0.2,
        height,
    )
bang[0,1].set_ylim(0, 10)
bang[0,1].set_title("2. Điểm số các môn học")
bang[0,1].set_xlabel("Môn học")
bang[0,1].set_ylabel("Điểm số")

#Câu 30
a = rng.normal(7, 1.2, 1000)
bang[1,0].hist(a, bins=20)
bang[1,0].axvline(np.mean(a), color = "red", label='Trung bình', linestyle="--")
bang[1,0].axvline(np.median(a), color = "yellow", label='Trung vị', linestyle="--")
bang[1,0].set_title("3. Phân bố 1000 điểm số")
bang[1,0].set_xlabel("Điểm")
bang[1,0].set_ylabel("Số lượng")
bang[1,0].legend()

#Câu 31
gio = rng.uniform(0, 8, size=100)
diem = np.clip(1.25*gio + rng.uniform(0, 0.8, size=100), 0, 10)
bang[1,1].scatter(gio, diem,)
bang[1,1].set_title("4. Mối tương quan giữa số giờ học và điểm số")
bang[1,1].set_xlabel("Số giờ học (h)")
bang[1,1].set_ylabel("Điểm số")
bang[1,1].grid(alpha = 0.2)

fig.suptitle("Tổng hợp 4 biểu đồ với Subplots", fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()