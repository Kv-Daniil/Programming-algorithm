n = int(input("Задати число: "))
res = n % 10 * 100 + n // 10 % 10 * 10 + n // 100
print(f'{res}')