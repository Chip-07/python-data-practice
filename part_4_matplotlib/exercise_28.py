from pathlib import Path
import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
temperature = [28, 30, 29, 31, 32, 30, 27]

plt.figure(figsize=(8, 4.5))
plt.plot(days, temperature, marker='o', label = "Nhiệt độ (˚C)")

plt.title("Biểu đồ nhiệt độ trong 7 ngày")
plt.xlabel("Ngày trong tuần")
plt.ylabel("Nhiệt độ (˚C)")

plt.grid(True, linestyle='--', alpha = 0.5)
plt.legend()

folder = Path(__file__).resolve().parent
plt.savefig(folder / "img_ex_28.png")

plt.show()