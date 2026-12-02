import matplotlib.pyplot as plt

subjects = ["Math", "Physics", "Programming", "English"]
scores = [8, 7, 9, 6]

plt.figure(figsize=(8, 4.5))
bars = plt.bar(subjects, scores)

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.2,
        height,
    )

max_diem = max(scores)
max_sub = subjects[scores.index(max_diem)]

plt.ylim(0, 10)
plt.title("Điểm số các môn học")
plt.xlabel("Môn học")
plt.ylabel("Điểm số")

plt.show()