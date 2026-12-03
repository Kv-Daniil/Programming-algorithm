import cmath

a = float(input("Введіть a: "))
b = float(input("Введіть b: "))
c = float(input("Введіть c: "))

if a == 0:
  if b == 0:
    if c == 0:
      print("Рівняння має безліч розв'язків (х — будь-яке число)")
    else:
      print("Розв'язків немає")
  else:
    x = -c / b
    print(f"Це лінійне рівняння. Корінь: x = {x}")
else:
  D = b**2 - 4 * a * c
  print(f"Дискримінант D = {D}")

  if D > 0:
    x1 = (-b + D**0.5) / (2 * a)
    x2 = (-b - D**0.5) / (2 * a)
    print(f"Два дійсні корені: x1 = {x1}, x2 = {x2}")
  elif D == 0:
    x = -b / (2 * a)
    print(f"Один дійсний корінь: x = {x}")
  else:

    x1 = (-b + cmath.sqrt(D)) / (2 * a)
    x2 = (-b - cmath.sqrt(D)) / (2 * a)
    print(f"Дискримінант від'ємний. Комплексні корені: x1 = {x1}, x2 = {x2}")