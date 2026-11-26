n = int(input("Кількість днів: "))

weeks = n // 7
days = (n % 7) % 10
print(f'{weeks} тиж {days} дн')
