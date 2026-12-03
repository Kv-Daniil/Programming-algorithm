n1 = int(input("Введіть ВАГУ: "))
n2 = str(input("Введіть КЛАС КВИТКА: "))

match n2:
    case "econom":
        if n1 > 20:
            print(f"{n1} econom → ", (n1 - 20)*15)
        else: print(f"{n1} econom → 0")
    case "business":
            if n1 > 30:
                print(f"{n1} business → ", (n1 - 30)*15)
            else: print(f"{n1} business → 0")
