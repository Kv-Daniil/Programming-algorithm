year = int(input("Ввести _: "))

match year:
    case 1 | 2 | 12 :
        print("Зима")
    case 3 | 4 | 5 :
        print("Весна")
    case 6 | 7 | 8 :
        print("Літо")
    case 9 | 10 | 11 :
        print("Осінь")
if year <= 0 or year >= 13:
    print("Помилка!")