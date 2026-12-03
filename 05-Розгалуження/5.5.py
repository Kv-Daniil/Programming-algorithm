a = float(input("Введіть сторону a: "))
b = float(input("Введіть сторону b: "))
c = float(input("Введіть сторону c: "))

if a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a):
    if a == b == c:
        print("Трикутник рівносторонній.")
    elif a == b or b == c or a == c:
        print("Трикутник рівнобедрений.")
    else:
        print("Трикутник різносторонній.")
else:
    print("Трикутник з такими сторонами не існує.")
