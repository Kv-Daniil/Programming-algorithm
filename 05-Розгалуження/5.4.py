x = int(input("Введіть координату x: "))
y = int(input("Введіть координату y: "))

if x == 0 and y == 0:
    print("Точка лежить у початку координат.")
elif x == 0:
    print(f"Точка лежить на осі 0 {y}.")
elif y == 0:
    print(f"Точка лежить на осі {x} 0.")
elif x > 0 and y > 0:
    print("I чверть")
elif x < 0 and y > 0:
    print("II чверть")
elif x < 0 and y < 0:
    print("III чверть")
else:
    print("IV чверть")