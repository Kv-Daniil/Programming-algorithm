print("(Перше - кількість рядків і стовпців. Друге - самі рядки матриці)")
m, n = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(m)]

above_sum = 0
below_sum = 0

for i in range(n):
    for j in range(n):
        if j > i:
            above_sum += matrix[i][j]
        elif j < i:
            below_sum += matrix[i][j]

print(f"вище = {above_sum}, нижче = {below_sum}")