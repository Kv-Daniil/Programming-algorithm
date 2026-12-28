print("(Перше - кількість рядків і стовпців. Друге - самі рядки матриці)")
m, n = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(m)]

total = 0
max_val = min_val = matrix[0][0]
max_pos = min_pos = (0, 0)

for i in range(m):
    for j in range(n):
        x = matrix[i][j]
        total += x
        if x > max_val:
            max_val = x
            max_pos = (i, j)
        if x < min_val:
            min_val = x
            min_pos = (i, j)

print(f"max={max_val} {max_pos}, min={min_val} {min_pos}, сума={total}")