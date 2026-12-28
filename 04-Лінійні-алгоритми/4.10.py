n = int(input("Впишіть дату: "))

data1 = n // 10000
data2 = (n // 100) % 100
data3 = n % 100
if data3 > 26:
    print(f'{data1:02d}.{data2:02d}.19{data3}')
else: print(f'{data1:02d}.{data2:02d}.20{data3}')