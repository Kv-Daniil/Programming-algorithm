mass = float(input("Маса: "))
height = float(input("Зріст: "))

formula = mass / height**2
formula_r = round(formula, 2)
print(f'IMT = {formula_r}')