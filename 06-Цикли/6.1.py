n = int(input("Введіть натуральне число n: "))

suma = 0
dobutok = 1

while n > 0:
    cyfra = n % 10      # Отримуємо останню цифру
    suma += cyfra       # Додаємо її до суми
    dobutok *= cyfra    # Множимо на поточний добуток
    n //= 10            # Відкидаємо останню цифру

print("Сума цифр:", suma)
print("Добуток цифр:", dobutok)