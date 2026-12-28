n = int(input("Ввести: ")) #12345

suma = 0
dobutok = 1

while n > 0:
    cyfra = n % 10
    #print(cyfra)      
    suma += cyfra       
    dobutok *= cyfra
    #print(dobutok)    
    n //= 10            

print(f'Сума цифр: {suma}')
print(f'Добуток цифр: {dobutok}')