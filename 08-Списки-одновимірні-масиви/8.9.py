n = list(map(int, input("Ввести, без ком: ").split())) #[3, 1, 3, 2, 1]

res = []
for x in n:
    if x not in res:
        res.append(x)

print(res)