print("(Спочатку розміри і рядки першої матриці, потім розміри і рядки другої)")
m, k1 = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(m)]

k2, n = map(int, input().split())
b = [list(map(int, input().split())) for _ in range(k2)]

if k1 != k2:
    print("Помилка: матриці несумісні за розмірами")
else:
    c = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            for t in range(k1):
                c[i][j] += a[i][t] * b[t][j]

    for row in c:
        print("".join(f"{x:4d}" for x in row))