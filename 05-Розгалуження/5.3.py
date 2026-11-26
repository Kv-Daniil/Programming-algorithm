n = int(input("Ввести рік: "))

calc_year = n / 4

if calc_year % 1 > 0 or n == 100:
    print("Рік не є високосним")

else: print("Високосний рік") or n == 400