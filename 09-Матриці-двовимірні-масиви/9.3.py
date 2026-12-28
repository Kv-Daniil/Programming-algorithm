print("(Перше - кількість рядків і стовпців. Друге - самі рядки матриці)")
m, n = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(m)]

for j in range(n):
    print("".join(f"{matrix[i][j]:4d}" for i in range(m)))