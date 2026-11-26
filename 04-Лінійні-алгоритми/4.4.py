n = 473
res = n % 10 * 100 + n // 10 % 10 * 10 + n // 100
print(f'{res}')