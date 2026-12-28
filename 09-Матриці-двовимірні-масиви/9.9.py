print("(Перше - кількість рядків і стовпців. Друге - самі рядки матриці)")
m, n = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(m)]

rotated = [[matrix[n - 1 - j][i] for j in range(n)] for i in range(n)]

for row in rotated:
    print("".join(f"{x:4d}" for x in row))