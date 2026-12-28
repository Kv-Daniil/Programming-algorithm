s = str(input("Ввести: ")) #"організація об'єднаних націй"
abbr = ""

s = " ".join(w.capitalize() for w in s.split())
print(s)

for i in range(len(s)):
    if s[i].isupper() and (i == 0 or s[i - 1] != "'"):
       abbr += s[i]

print(abbr)