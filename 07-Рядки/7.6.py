s = str(input("Ввести: ")) #"абракадабра"
x = []

for i in range(len(s)):
    if s[i] == "а":
        x.append(i)

numbers = s.count('а')
x = " ".join(str(j) for j in x)

print(f"a {numbers} разів, індекси {x}")