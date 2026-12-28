n = int(input("Ввести оцінку: "))

if n >= 90 or n == 100:
    print("A")
if n >= 82 and n <= 89:
    print("B")
if n >= 74 and n <= 81:
    print("C")
if n >= 64 and n <= 73:
    print("D")
if n >= 60 and n <= 63:
    print("E")
if n >= 35 and n <= 59:
    print("FX")
if n >= 0 and n <= 34:
    print("F")