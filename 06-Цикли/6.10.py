n = int(input("n: "))

if n <= 1:
    print("Не досконале")
else:
    divs_sum = 0
    for d in range(1, n // 2 + 1):
        if n % d == 0:
            divs_sum += d

    if divs_sum == n:
        print("Досконале")
    else:
        print("Не досконале")