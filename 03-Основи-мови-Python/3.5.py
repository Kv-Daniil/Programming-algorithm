import math

x1 = float(input("Введіть x1: "))
y1 = float(input("Введіть y1: "))

x2 = float(input("Введіть x2: "))
y2 = float(input("Введіть y2: "))

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

print(f"Відстань між точками: {distance:.2f}")
