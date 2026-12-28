n = int(input("Натуральне число: "))

if n <= 1:
    print("Ні те, ні се")
else:
    is_prime = True
    i = 2
    while i * i <= n:
        if n % i == 0:
            is_prime = False
            break
        i += 1
        
    print("Просте" if is_prime else "Не просте")