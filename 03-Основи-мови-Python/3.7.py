n1 = int(input("Сума: "))
n2 = int(input("Відсотки: "))
n3 = int(input("За скільки років: "))

formula = n1 * (1 + n2/100)**n3
print(f'{formula:.0f}')
