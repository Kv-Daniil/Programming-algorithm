time = int(input("Введіть секунди: "))

hours = time // 3600
minutes = (time % 3600) // 60
seconds = time % 60

print(f'{hours}:{minutes:02d}:{seconds:02d}')