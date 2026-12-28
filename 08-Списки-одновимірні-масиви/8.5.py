n = list(map(int, input("Ввести, без ком: ").split())) #[1,2,3,4]
b = len(n)
res = []

for i in range(b - 1, -1, -1):
    res.append(n[i])

print(res)