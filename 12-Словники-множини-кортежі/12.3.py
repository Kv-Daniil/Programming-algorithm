a = [3, 1, 4, 1, 5, 9, 2, 6, 5]
sample = [3, 1, 4, 1, 5]

# 1. Через set (порядок не гарантується)
unique_set = set(sample)

# 2. Зі збереженням порядку першої появи (через dict / seen set)
seen = set()
unique_ordered = []
for x in sample:
    if x not in seen:
        seen.add(x)
        unique_ordered.append(x)

print("Через set:", unique_set)
print("Зі збереженням порядку:", unique_ordered)