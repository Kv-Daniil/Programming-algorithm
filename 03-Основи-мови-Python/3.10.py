a = int(input("Кількість хвилин розмови: "))
b = float(input("Ціну за хвилину: "))
c = int(input("ПДВ (%): "))

subtotal = a * b
vat_amount = subtotal * (c / 100)
total = subtotal + vat_amount

print("------------------------------")
print(f"без ПДВ: {subtotal}")
print(f"ПДВ: {vat_amount}")
print(f"разом: {total}")