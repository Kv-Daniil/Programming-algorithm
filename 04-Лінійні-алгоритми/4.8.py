n = int(input("Задати число: "))

meter = n // 100
cm = n % 100
dyim = n // 2.54
print(f'{meter} м {cm} см {dyim:.0f} дюймів')