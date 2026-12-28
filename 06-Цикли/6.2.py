n = int(input("Ввести: ")) #70524

n_print = n + 0
count_1 = 0
count_2 = 0

while n > 0:
    digit = n % 10
    #print(digit)
    count_1 += 1
    n = n // 10
    if digit % 2 == 0:
        count_2 += 1
        #print(f' Цифр: {digit}')

print(f'{n_print} → Цифр = {count_1}, Парних = {count_2}')
