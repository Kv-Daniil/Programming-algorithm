n = int(input("Введіть хвилини: "))

doba = n // 1440
hours = (n % 1440) // 60
minutes = n % 60
print(f'{doba} діб {hours} год {minutes} хв')