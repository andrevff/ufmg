n = int()
soma_pares = 0
soma_impares = 0

while n >= 0:
    if n % 2 == 0:
        soma_pares += n
    else:
        soma_impares += n
    
    n = int(input("Digite um número: "))

print("Soma pares:", soma_pares)
print("Soma ímpares:", soma_impares)