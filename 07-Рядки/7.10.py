s = str(input("Ввести: ")) #"абракадабра"

words = list(s)
print(words)
m = max(words, key=words.count)
counting = s.count(m)

print(f" \"абракадабра\"  {m}, {counting} разів ")