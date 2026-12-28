s = str(input("Впишіть речення: "))
s = s.lower()

s = s.replace(" ", "")
s = s.replace(",", "")
s = s.replace(".", "")

if s[::-1] == s:
    print('так')
else:
    print('ні')