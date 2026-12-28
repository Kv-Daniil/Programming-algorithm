a = list(map(int, input("Ввести, без ком: ").split())) #[1,2,3,4]

product = 1
total = sum(a)
for x in a:
    product *= x
n = len(a)
ser = total / n

print(f"сума {total}, добуток {product}, n={n}, середнє {ser:.2f}")