print("(Перше - кількість рядків і стовпців. Друге - самі рядки матриці)")
m, n = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(m)]

row_sums = [sum(row) for row in matrix]
col_sums = [sum(matrix[i][j] for i in range(m)) for j in range(n)]

print("рядки:", *row_sums)
print("стовпці:", *col_sums)