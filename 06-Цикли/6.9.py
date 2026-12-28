n = int(input("Ввести: ")) #20

primes = []
for i in range(2, n + 1):
    is_prime = True
    d = 2
    while d * d <= i:
        if i % d == 0:
            is_prime = False
            break
        d += 1
    if is_prime:
        primes.append(i)

print(*primes)
print("Кількість:", len(primes)) #