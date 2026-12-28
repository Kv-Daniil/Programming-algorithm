n = int(input("Ввести: ")) #12
s = 1
count = 0

while s <= n:
    if n % s == 0:
        print(s)
        count += 1
    s += 1
print(count)