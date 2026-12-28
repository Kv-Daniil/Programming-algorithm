n = list(map(int, input("Ввести, без ком: ").split())) #[1,2,3,4,5]
b = len(n)

for i in range(b // 2):
    n[i], n[b - 1 - i] = n[b - 1 - i], n[i]

print(n)