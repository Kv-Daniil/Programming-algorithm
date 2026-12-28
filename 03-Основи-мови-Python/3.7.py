suma = int(input("Сума: "))
percent = int(input("Відсотки: "))
years = int(input("За скільки років: "))

formula = suma * (1 + percent/100)**years
print(f'{formula:.2f}')
