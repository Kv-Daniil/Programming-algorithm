print("(Перше - кількість рядків і стовпців. Друге - самі рядки матриці)")
m, n = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(m)]

pos = neg = zero = 0

for row in matrix:
    for x in row:
        if x > 0:
            pos += 1
        elif x < 0:
            neg += 1
        else:
            zero += 1

print(f"додатних {pos}, від'ємних {neg}, нулів {zero}")