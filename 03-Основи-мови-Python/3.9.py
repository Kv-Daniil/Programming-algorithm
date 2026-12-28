import math
a = int(input("Введіть 1 число: "))
b = int(input("Введіть 2 число: "))
high = math.gcd(a,b)
low = a*b // high

print(f"НСД = {high}, НСК = {low}")
