numbers = [1, 2, 2, 3, 1, 4, 2, 5, 3, 1]
dic = {}
for x in numbers:
    if x in dic:
        dic[x] += 1
    else:
        dic[x] = 1
print(dic)

max_key = None
max_count = 0

for key in dic:
    if dic[key] > max_count:
        max_count = dic[key]
        max_key = key
print("Phần tử xuất hiện nhiều nhất:", max_key, "với", max_count, "lần")