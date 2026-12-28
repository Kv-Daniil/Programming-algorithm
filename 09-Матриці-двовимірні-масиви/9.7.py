print("(Cпочатку кількість рядків, далі матриця, потім два індекси рядків і два індекси стовпців)")
m, n = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(m)]
r1, r2 = map(int, input().split())
c1, c2 = map(int, input().split())

matrix[r1], matrix[r2] = matrix[r2], matrix[r1]

for row in matrix:
    row[c1], row[c2] = row[c2], row[c1]

for row in matrix:
    print("".join(f"{x:4d}" for x in row))