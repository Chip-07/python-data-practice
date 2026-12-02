import matplotlib.pyplot as plt

activities = ["Study", "Gaming", "Coding", "Entertainment"]
hours = [5, 2, 6, 3]

plt.figure(figsize=(6.5, 6.5))
plt.pie(hours, labels=activities, autopct="%.1f%%")
plt.title("Phân bổ thời gian sử dụng máy tính")
plt.axis("equal")
plt.show()