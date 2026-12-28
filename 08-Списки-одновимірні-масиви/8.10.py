a = list(map(int, input("Ввести перше, без ком: ").split())) #[1, 3, 5]
b = list(map(int, input("Ввести друге, без ком: ").split())) #[2, 3, 8]

res = []
i = j = 0

while i < len(a) and j < len(b):
    if a[i] <= b[j]:
        res.append(a[i])
        i += 1
    else:
        res.append(b[j])
        j += 1

res.extend(a[i:])
res.extend(b[j:])

print(res) 