a = list(map(int, input("Ввести, без ком: ").split())) #[1, -5, 0, 7, -2]

for i in a:
    if i > 0 and i != 0:
        print(f"Додатнє: {i}")
    if i < 0 and i != 0:
        print(f"Від'ємне: {i}")
    if i == 0:
        print(f"Нуль: {i}")
