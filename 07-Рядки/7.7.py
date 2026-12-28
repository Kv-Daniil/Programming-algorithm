s = str(input("Ввести: ")) #"тел. 380-67-123"

result = []
count = 0

for ch in s:
    if ch.isdigit():
        result.append("#")
        count += 1
    else:
        result.append(ch)

new_s = "".join(result)
print(f'"{new_s}", замін {count}')