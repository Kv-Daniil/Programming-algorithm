#n = 0
#print(1*2*3*4*5)

sum = int(input("Число "))
n = 0

for i in range(1, *sum):
    n += i
    print(n)