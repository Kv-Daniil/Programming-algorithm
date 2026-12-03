import math
a = float(input("Введіть перший катет (a): "))
b = float(input("Введіть другий катет (b): "))

c = math.sqrt(a**2 + b**2)  
perimeter = a + b + c       
area = 0.5 * a * b          

print(f"Результати обчислень:")
print(f"Гіпотенуза (c): {c:.2f}")
print(f"Периметр (P):   {perimeter:.2f}")
print(f"Площа (S):      {area:.2f}")