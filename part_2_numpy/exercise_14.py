import numpy as np

scores = np.array([7, 8, 9, 6, 5, 8, 9, 10, 7, 6])
print("Trung bình:", np.mean(scores))
print("Trung vị:", np.median(scores))
print("Độ lệch chuẩn:", np.std(scores))
print("Max:", np.max(scores))
print("Min:", np.min(scores))
print("Số điểm >= 8:", np.sum(scores >= 8))
new_scores = (scores - np.min(scores)) / (np.max(scores) - np.min(scores))
print(scores)
print(new_scores)