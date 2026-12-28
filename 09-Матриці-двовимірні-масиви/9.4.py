print("(Перше - кількість рядків і стовпців. Друге - самі рядки матриці)")
m, n = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(m)]

main_sum = 0
sec_sum = 0

for i in range(n):
    main_sum += matrix[i][i]
    sec_sum += matrix[i][n - 1 - i]

print(f"головна = {main_sum}, побічна = {sec_sum}")