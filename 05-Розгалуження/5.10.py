n1 = int(input("Введіть вік: "))
n2 = str(input("Введіть стать: "))

match n2:
    case "чоловіча":
        if 18 <= n1 <= 65:
            print("ні")
        else: 
            print("так")
    case "жіноча":
        if 18 <= n1 <= 60:
            print("ні")
        else: 
            print("так")