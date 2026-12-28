n = int(input("Ввести: ")) #54902

max_digit = n % 10
min_digit = n % 10
temp = n // 10

while temp > 0:
    digit = temp % 10
    if digit > max_digit:
        max_digit = digit
    if digit < min_digit:
        min_digit = digit
    temp //= 10

print(f"max = {max_digit}, min = {min_digit}")