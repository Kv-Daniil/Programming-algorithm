n = list(map(int, input("Ввести, без ком: ").split())) #[1, -5, 3, -2]
n_2 = n.copy()
count_n = 0

for i in n:
    if i < 0:
        n.remove(i)
        count_n += 1
print(f"{n_2}  {list(map(int, n))}, видалено {count_n}")