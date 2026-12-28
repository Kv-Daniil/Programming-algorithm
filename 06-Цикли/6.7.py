n = int(input("Ввести: ")) #7
x = [0]
suma = 0
a, b = 0, 1

for i in range(n):
    a, b = b, a + b
    suma = n + a
    x.append(a)

print(f"{n} -> {x}, сума = {suma}")