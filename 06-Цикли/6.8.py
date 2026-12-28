n, s= 1, 1

while True:
    n = n * s
    s += 1
    print(n)
    if n >= 120:
        break
    
n = 17
total = 0

for i in range(1, n + 1):
    total += i
    if i < n:
        print(i, end="+")
    else:
        print(i, end="=")

print(total) 