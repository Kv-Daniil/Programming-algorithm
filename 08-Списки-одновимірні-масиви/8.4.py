n = list(map(int, input("Ввести, без ком: ").split())) #[10, 20, 30, 40]

even_sum = 0
odd_sum = 0

for i, x in enumerate(n):
    if i % 2 == 0:
        even_sum += x
    else:
        odd_sum += x

print(f"парні індекси {even_sum}, непарні {odd_sum}")