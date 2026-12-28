print("(Перше - кількість рядків і стовпців. Друге - самі рядки матриці)")
m, n = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(m)]

matrix.sort(key=sum)

for row in matrix:
    print("".join(f"{x:4d}" for x in row))