n = int(input("Двоцифрове число: "))

reverse_num = (n % 10)*10 + n//10

plus_num = n + reverse_num
print(f'Вивід: {reverse_num} Сума: {plus_num}')